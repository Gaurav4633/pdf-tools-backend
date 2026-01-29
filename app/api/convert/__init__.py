from flask import Blueprint

convert_bp = Blueprint("convert", __name__)

# import routes AFTER blueprint
from .word_to_pdf import *
from .pdf_to_word import *
from .excel_to_pdf import *
from .ppt_to_pdf import *
from .pdf_to_excel import *
from .pdf_to_ppt import *
from .image_to_pdf import *
from .pdf_to_image import *

def register_convert_routes(app):
    app.register_blueprint(convert_bp, url_prefix="/api/convert")
