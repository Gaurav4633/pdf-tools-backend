from . import pdf_bp
from app.utils.response import error_response

@pdf_bp.route('/sign', methods=['POST'])
def sign():
    return error_response("Not implemented", status_code=501)
