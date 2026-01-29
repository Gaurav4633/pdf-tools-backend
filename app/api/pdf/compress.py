from flask import request
from app.api.pdf import pdf_bp
from app.utils.response import success_response, error_response
from app.utils.file_utils import save_upload, clean_file
from app.services.pdf.compress_service import compress_pdf
import os

@pdf_bp.route('/compress', methods=['POST'])
def compress():
    file = request.files.get('file')
    power = request.form.get('power', 2, type=int)
    
    if not file:
        return error_response("No file provided")
        
    path = None
    try:
        path, _ = save_upload(file)
        if not path:
             return error_response("Invalid file")

        output_path = compress_pdf(path, power)
        
        filename = os.path.basename(output_path)
        return success_response("PDF compressed successfully", {"file": filename})
        
    except Exception as e:
        return error_response(str(e))
    finally:
        if path:
            clean_file(path)
