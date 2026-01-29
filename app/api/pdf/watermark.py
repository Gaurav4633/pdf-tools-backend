from . import pdf_bp
from app.utils.response import error_response

@pdf_bp.route('/watermark', methods=['POST'])
def watermark():
    return error_response("Not implemented", status_code=501)
