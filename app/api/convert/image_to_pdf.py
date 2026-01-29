from flask import request
from app.api.convert import convert_bp
from app.utils.response import success_response, error_response
from app.utils.file_utils import save_upload, clean_file
from app.services.convert.image_to_pdf_service import image_to_pdf
import os

@convert_bp.route("/image-to-pdf", methods=["POST"])
def image_to_pdf_api():
    files = request.files.getlist("images")


    if not files or len(files) == 0:
        return error_response("No images provided")

    paths = []
    try:
        for file in files:
            if not file or file.filename == "":
                continue

            path, _ = save_upload(file)
            if path:
                paths.append(path)

        # 🔴 IMPORTANT CHECK
        if len(paths) == 0:
            return error_response("No valid images uploaded")

        output_path = image_to_pdf(paths)
        filename = os.path.basename(output_path)

        return success_response(
            "Images converted to PDF successfully",
            {"file": filename}
        )

    except Exception as e:
        return error_response(str(e))

    finally:
        for p in paths:
            clean_file(p)
