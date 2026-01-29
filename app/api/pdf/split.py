from flask import request
from app.api.pdf import pdf_bp
from app.utils.response import success_response, error_response
from app.utils.file_utils import save_upload, clean_file
from app.services.pdf.split_service import split_pdf
import json
import os

@pdf_bp.route('/split', methods=['POST'])
def split():
    file = request.files.get('file')
    # pages can be json string like "[(0,1), (2,5)]"
    ranges_str = request.form.get('ranges') 
    
    if not file:
        return error_response("No file provided")
        
    path = None
    try:
        path, _ = save_upload(file)
        if not path:
             return error_response("Invalid file")

        ranges = None
        if ranges_str:
            try:
                ranges = json.loads(ranges_str)
            except:
                return error_response("Invalid ranges format. Expected JSON list of tuples.")

        output_files = split_pdf(path, ranges)
        
        filenames = [os.path.basename(f) for f in output_files]
        return success_response("PDF split successfully", {"files": filenames})
        
    except Exception as e:
        return error_response(str(e))
    finally:
        if path:
            clean_file(path)
