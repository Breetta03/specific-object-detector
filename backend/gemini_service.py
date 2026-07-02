import os
import json
import re
import time

from PIL import Image
from google import genai
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

print(
    "API KEY:",
    api_key[:10] if api_key else "NOT FOUND"
)

client = genai.Client(
    api_key=api_key
)


def detect_object(image_path, object_name):

    image = Image.open(image_path)

    prompt = f"""
Find ONLY the object: "{object_name}"

Return ONLY JSON.

[
    {{
        "object":"{object_name}",
        "box_2d":[ymin,xmin,ymax,xmax]
    }}
]

Coordinates must be normalized between 0 and 1000.

If the object is not found return [].
"""

    for attempt in range(3):

        try:

            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=[prompt, image]
            )

            result = response.text

            result = re.sub(
                r"```json|```",
                "",
                result
            ).strip()

            detections = json.loads(result)

            return detections

        except json.JSONDecodeError:

            print(
                "JSON ERROR: Invalid response"
            )

            return {
                "success": False,
                "message": "Invalid response from Gemini."
            }

        except Exception as e:

            print(
                f"GEMINI ATTEMPT {attempt + 1}:",
                str(e)
            )

            if attempt < 2:
                print(
                    "Retrying in 3 seconds..."
                )
                time.sleep(3)

    return {
        "success": False,
        "message": (
            "Gemini service temporarily unavailable. "
            "Please try again."
        )
    }