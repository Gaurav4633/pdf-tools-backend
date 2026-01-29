from flask import request
from . import convert_bp
from app.utils.response import success_response, error_response
from app.utils.file_utils import save_upload, clean_file
from app.services.convert.libreoffice_service import convert_to_pdf
import os

@convert_bp.route('/excel-to-pdf', methods=['POST'])
def excel_to_pdf():
    file = request.files.get('file')
    if not file:
        return error_response("No file provided")
        
    path = None
    try:
        path, _ = save_upload(file)
        if not path:
             return error_response("Invalid file")

        output_path = convert_to_pdf(path)
        
        filename = os.path.basename(output_path)
        return success_response("Converted to PDF successfully", {"file": filename})
        
    except Exception as e:
        return error_response(str(e))
    finally:
        if path:
            clean_file(path)
