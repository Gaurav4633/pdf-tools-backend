import os

    # Base directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    
class Config:
    # Storage configuration
    STORAGE_DIR = os.path.join(BASE_DIR, 'storage')
    UPLOAD_FOLDER = os.path.join(BASE_DIR, "storage", "uploads")
    OUTPUT_FOLDER = os.path.join(BASE_DIR, "storage", "outputs")
    TEMP_FOLDER = os.path.join(STORAGE_DIR, 'temp')
    
    # File constraints
    MAX_CONTENT_LENGTH = 50 * 1024 * 1024  # 50MB
    ALLOWED_EXTENSIONS = {
      
    'pdf',

    # word
    'doc', 'docx',

    # excel
    'xls', 'xlsx',

    # ppt
    'ppt', 'pptx',

    # images ✅
    'jpg', 'jpeg', 'png'
}

    # Ensure directories exist
    @classmethod
    def init_app(cls, app):
        os.makedirs(cls.UPLOAD_FOLDER, exist_ok=True)
        os.makedirs(cls.OUTPUT_FOLDER, exist_ok=True)
        os.makedirs(cls.TEMP_FOLDER, exist_ok=True)
