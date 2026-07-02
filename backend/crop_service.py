from PIL import Image


def crop_object(
    image_path,
    box,
    crop_path
):

    image = Image.open(image_path)

    width, height = image.size

    ymin, xmin, ymax, xmax = box

    xmin = int((xmin / 1000) * width)
    xmax = int((xmax / 1000) * width)

    ymin = int((ymin / 1000) * height)
    ymax = int((ymax / 1000) * height)

    cropped = image.crop(
        (xmin, ymin, xmax, ymax)
    )
    if cropped.mode == "RGBA":
        cropped = cropped.convert("RGB")
    cropped.save(crop_path)

    return crop_path