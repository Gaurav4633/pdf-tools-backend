import os
import uuid
import shutil
from werkzeug.utils import secure_filename
from flask import current_app

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in current_app.config['ALLOWED_EXTENSIONS']

def save_upload(file):
    """Saves an uploaded file to the upload folder with a unique name."""
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        unique_id = str(uuid.uuid4())
        ext = filename.rsplit('.', 1)[1].lower()
        unique_filename = f"{unique_id}.{ext}"
        
        filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], unique_filename)
        file.save(filepath)
        return filepath, unique_filename
    return None, None

def get_output_path(original_filename, suffix='processed', ext=None):
    """Generates a path for the output file."""
    unique_id = str(uuid.uuid4())
    if ext is None:
        ext = original_filename.rsplit('.', 1)[1].lower() if '.' in original_filename else 'pdf'
    
    filename = f"{unique_id}_{suffix}.{ext}"
    return os.path.join(current_app.config['OUTPUT_FOLDER'], filename)

def clean_file(filepath):
    """Removes a file if it exists."""
    try:
        if os.path.exists(filepath):
            os.remove(filepath)
    except Exception as e:
        print(f"Error cleaning file {filepath}: {e}")
