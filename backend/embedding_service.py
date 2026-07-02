from google import genai
from dotenv import load_dotenv
import os
from PIL import Image
import time
load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)
def generate_embedding(image_path):

    image = Image.open(image_path)

    for attempt in range(3):

        try:

            response = client.models.embed_content(
                model="gemini-embedding-2",
                contents=[image]
            )

            return response.embeddings[0].values

        except Exception as e:

            print(e)

            time.sleep(2)

    raise Exception(
        "Embedding generation failed."
    )