from sqlalchemy import text
from backend.postgres_db import engine


def find_similar(embedding):

    embedding_str = "[" + ",".join(
        str(x) for x in embedding
    ) + "]"

    with engine.begin() as conn:

        result = conn.execute(
            text("""
                SELECT
                    object_name,
                    cropped_image_path,
                    image_path,
                    1 - (
                        embedding <=>
                        CAST(:embedding AS vector)
                    ) AS similarity

                FROM detections_vector

                ORDER BY embedding <=>
                CAST(:embedding AS vector)

                LIMIT 5
            """),
            {
                "embedding": embedding_str
            }
        )

        return result.fetchall()