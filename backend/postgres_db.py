from sqlalchemy import create_engine
from sqlalchemy import text
import json
import os
from dotenv import load_dotenv
from pgvector.sqlalchemy import Vector

load_dotenv()

DATABASE_URL = os.getenv("NEON_DATABASE_URL")

engine = create_engine(
    DATABASE_URL
)

def save_embedding(
    object_name,
    image_path,
    crop_path,
    embedding
):

    with engine.begin() as conn:

        conn.execute(
            text("""
                INSERT INTO detections_vector
                (
                    object_name,
                    image_path,
                    cropped_image_path,
                    embedding
                )
                VALUES
                (
                    :object_name,
                    :image_path,
                    :crop_path,
                    :embedding
                )
            """),
            {
                "object_name": object_name,
                "image_path": image_path,
                "crop_path": crop_path,
                "embedding": embedding
            }
        )