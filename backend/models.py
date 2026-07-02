from backend.database import get_connection


def insert_detection(
    object_name,
    original_image,
    output_image,
    ymin,
    xmin,
    ymax,
    xmax
):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO detections (
            object_name,
            original_image,
            output_image,
            ymin,
            xmin,
            ymax,
            xmax
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (
            object_name,
            original_image,
            output_image,
            ymin,
            xmin,
            ymax,
            xmax
        )
    )

    conn.commit()

    detection_id = cursor.lastrowid

    conn.close()

    return detection_id


def get_all_detections():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM detections ORDER BY id DESC"
    )

    data = cursor.fetchall()

    conn.close()

    return data


def get_detection_by_id(detection_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM detections WHERE id=?",
        (detection_id,)
    )

    data = cursor.fetchone()

    conn.close()

    return data