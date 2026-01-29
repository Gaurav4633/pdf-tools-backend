from pdf2image import convert_from_path
import os
from app.utils.file_utils import get_output_path

def pdf_to_images(pdf_path):
    images = convert_from_path(pdf_path, dpi=200)

    output_files = []
    base = os.path.splitext(os.path.basename(pdf_path))[0]

    for i, img in enumerate(images, start=1):
        output_path = get_output_path(
            f"{base}.png",
            suffix=f"page_{i}",
            ext="png"
        )

        img.save(output_path, "PNG")
        output_files.append(os.path.basename(output_path))

    return output_files
