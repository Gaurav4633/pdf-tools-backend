import os

def validate_pdf(filepath):
    """Simple validation to check if file exists and has pdf extension."""
    if not os.path.exists(filepath):
        return False, "File does not exist"
    if not filepath.lower().endswith('.pdf'):
        return False, "File is not a PDF"
    return True, None

def validate_file_exists(filepath):
    if not os.path.exists(filepath):
        return False, "File does not exist"
    return True, None
