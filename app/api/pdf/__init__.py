from flask import Blueprint

# 1️⃣ Main PDF blueprint
pdf_bp = Blueprint("pdf", __name__)

# 2️⃣ Download blueprint import
from .download import download_bp

# 3️⃣ Import all pdf routes (jo pdf_bp use karti hain)
from .compress import *
from .merge import *
from .split import *
from .rotate import *
from .watermark import *
from .sign import *

def register_pdf_routes(app):
    # main pdf routes
    app.register_blueprint(pdf_bp, url_prefix="/api/pdf")

    # download route (usually without prefix)
    app.register_blueprint(download_bp, url_prefix="/api/pdf")
