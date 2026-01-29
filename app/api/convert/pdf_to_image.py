from flask import request
from app.api.convert import convert_bp
from app.utils.response import success_response, error_response
from app.utils.file_utils import save_upload, clean_file
from app.services.convert.pdf_to_image_service import pdf_to_images
import os

@convert_bp.route("/pdf-to-image", methods=["POST"])
def pdf_to_image_api():
    file = request.files.get("file")
    if not file:
        return error_response("No PDF provided")

    path = None
    try:
        path, _ = save_upload(file)

        images = pdf_to_images(path)

        return success_response(
            "PDF converted to images successfully",
            {"images": images}
        )

    except Exception as e:
        return error_response(str(e))

    finally:
        if path:
            clean_file(path)

