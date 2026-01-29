from flask import request
from app.api.convert import convert_bp
from app.utils.response import success_response, error_response
from app.utils.file_utils import save_upload, clean_file
from app.services.convert.pdf_to_excel_pipeline import convert_pdf_to_excel_pipeline
import os

@convert_bp.route("/pdf-to-excel", methods=["POST"])
def pdf_to_excel():
    file = request.files.get("file")
    if not file:
        return error_response("No PDF provided")

    path = None
    try:
        path, _ = save_upload(file)
        if not path:
            return error_response("Invalid PDF")

        output_path = convert_pdf_to_excel_pipeline(path)
        filename = os.path.basename(output_path)

        return success_response(
            "PDF converted to Excel successfully",
            {"file": filename}
        )

    except Exception as e:
        return error_response(str(e))

    finally:
        if path:
            clean_file(path)
