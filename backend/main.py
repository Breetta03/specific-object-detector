import os
import shutil
import uuid

from fastapi import FastAPI, UploadFile, File, Form

from backend.gemini_service import detect_object
from backend.draw_boxes import draw_boxes
from backend.crop_service import crop_object
from backend.embedding_service import generate_embedding
from backend.similarity_service import find_similar
from backend.postgres_db import save_embedding

from backend.models import (
    insert_detection,
    get_all_detections,
    get_detection_by_id
)

app = FastAPI()


@app.post("/detect")
async def detect(
    object_name: str = Form(...),
    image: UploadFile = File(...)
):

    image_id = str(uuid.uuid4())

    original_path = f"uploads/original/{image_id}.jpg"
    output_path = f"uploads/output/{image_id}_output.jpg"
    crop_path = f"uploads/cropped/{image_id}_crop.jpg"

    with open(original_path, "wb") as buffer:
        shutil.copyfileobj(image.file, buffer)

    detections = detect_object(
        original_path,
        object_name
    )

    if isinstance(detections, dict) and not detections.get("success", True):
        return detections

    if len(detections) == 0:
        return {
            "success": False,
            "message": f"{object_name} not found"
        }

    draw_boxes(
        original_path,
        detections,
        output_path
    )

    detection = detections[0]

    ymin, xmin, ymax, xmax = detection["box_2d"]

    crop_object(
        original_path,
        detection["box_2d"],
        crop_path
    )

    # Generate IMAGE embedding
    try:

        embedding = generate_embedding(
        crop_path
        )

    except Exception:

        return {
        "success": False,
        "message": "Embedding service is temporarily unavailable. Please try again."
        }

    # Search similar images
    similar_objects = find_similar(
        embedding
    )

    matches = []

    for row in similar_objects:

        similarity = round(
            row.similarity * 100,
            2
        )

        matches.append({
            "object": row.object_name,
            "image": row.cropped_image_path,
            "similarity": similarity
        })

    # Duplicate check
    if len(matches) > 0:

        if matches[0]["similarity"] > 95:

            return {
        "success": False,
        "message": "Duplicate image already exists.",
        "similarity": matches[0]["similarity"],
        "existing_image": matches[0]["image"],
        "uploaded_image": crop_path
        }

    # Save vector to NeonDB
    save_embedding(
        object_name,
        original_path,
        crop_path,
        embedding
    )

    # Save detection history to SQLite
    detection_id = insert_detection(
        object_name,
        original_path,
        output_path,
        ymin,
        xmin,
        ymax,
        xmax
    )

    return {
        "success": True,
        "id": detection_id,
        "object": object_name,
        "coordinates": detection["box_2d"],
        "output_image": output_path,
        "similar_objects": matches
    }


@app.get("/history")
def history():

    data = get_all_detections()

    return {
        "detections": data
    }


@app.get("/history/{detection_id}")
def history_by_id(detection_id: int):

    data = get_detection_by_id(
        detection_id
    )

    return {
        "detection": data
    }