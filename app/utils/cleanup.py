import os
import time
from flask import current_app

def cleanup_old_files(max_age_seconds=3600):
    """
    Deletes files in upload, output, and temp folders older than max_age_seconds.
    """
    folders = [
        current_app.config['UPLOAD_FOLDER'],
        current_app.config['OUTPUT_FOLDER'],
        current_app.config['TEMP_FOLDER']
    ]
    
    now = time.time()
    
    for folder in folders:
        if not os.path.exists(folder):
            continue
            
        for filename in os.listdir(folder):
            filepath = os.path.join(folder, filename)
            try:
                if os.path.isfile(filepath):
                    file_age = now - os.path.getmtime(filepath)
                    if file_age > max_age_seconds:
                        os.remove(filepath)
            except Exception as e:
                print(f"Error deleting {filepath}: {e}")
