from PIL import Image
from app.utils.file_utils import get_output_path

def image_to_pdf(image_paths):
    if not image_paths or len(image_paths) == 0:
        raise Exception("No valid image paths provided")

    images = []

    for path in image_paths:
        img = Image.open(path)
        if img.mode != "RGB":
            img = img.convert("RGB")
        images.append(img)

    if len(images) == 0:
        raise Exception("No images could be processed")

    # 🔥 ALWAYS save in OUTPUT_FOLDER
    output_path = get_output_path(
        "images.pdf",
        suffix="images_to_pdf",
        ext="pdf"
    )

    images[0].save(
        output_path,
        save_all=True,
        append_images=images[1:]
    )

    return output_path
