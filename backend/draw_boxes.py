import cv2
import os


def draw_boxes(
    image_path,
    detections,
    output_path
):

    image = cv2.imread(image_path)

    height, width = image.shape[:2]

    for detection in detections:

        object_name = detection["object"]

        ymin, xmin, ymax, xmax = detection["box_2d"]

        xmin = int((xmin / 1000) * width)
        xmax = int((xmax / 1000) * width)

        ymin = int((ymin / 1000) * height)
        ymax = int((ymax / 1000) * height)

        cv2.rectangle(
            image,
            (xmin, ymin),
            (xmax, ymax),
            (0, 255, 0),
            2
        )

        cv2.putText(
            image,
            object_name,
            (xmin, ymin - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )

    cv2.imwrite(output_path, image)

    return output_path