from flask import request
from app.api.pdf import pdf_bp
from app.utils.response import success_response, error_response
from app.utils.file_utils import save_upload, clean_file
from app.services.pdf.merge_service import merge_pdfs
import os

@pdf_bp.route('/merge', methods=['POST'])
def merge():
    files = request.files.getlist('files')

    if not files or len(files) < 2:
        return error_response("At least 2 PDF files are required")

    paths = []

    try:
        for file in files:
            path, _ = save_upload(file)
            if not path:
                return error_response("Invalid file")
            paths.append(path)

        output_path = merge_pdfs(paths)
        filename = os.path.basename(output_path)

        return success_response(
            "PDFs merged successfully",
            {"file": filename}
        )

    except Exception as e:
        return error_response(str(e))

    finally:
        for path in paths:
            clean_file(path)
