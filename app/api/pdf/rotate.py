from flask import request
from app.api.pdf import pdf_bp
from app.utils.response import success_response, error_response
from app.utils.file_utils import save_upload, clean_file
from app.services.pdf.rotate_service import rotate_pdf
import os

@pdf_bp.route('/rotate', methods=['POST'])
def rotate():
    file = request.files.get('file')
    angle = request.form.get('angle', type=int)
    
    if not file:
        return error_response("No file provided")
    if angle is None:
        return error_response("Angle is required")
        
    path = None
    try:
        path, _ = save_upload(file)
        if not path:                                                               
             return error_response("Invalid file")

        output_path = rotate_pdf(path, angle)
        
        filename = os.path.basename(output_path)
        return success_response("PDF rotated successfully", {"file": filename})
        
    except Exception as e:
        return error_response(str(e))
    finally:
        if path:
            clean_file(path)
