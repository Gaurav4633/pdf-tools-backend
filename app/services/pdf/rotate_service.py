from PyPDF2 import PdfReader, PdfWriter
from app.utils.file_utils import get_output_path

def rotate_pdf(file_path, angle):
    """
    Rotates all pages of a PDF by angle (90, 180, 270).
    """
    if angle not in [90, 180, 270, -90, -180, -270]:
        raise ValueError("Angle must be a multiple of 90 degrees")

    reader = PdfReader(file_path)
    writer = PdfWriter()
    
    try:
        for page in reader.pages:
            writer.add_page(page.rotate(angle))
            
        output_path = get_output_path(file_path, suffix="rotated")
        with open(output_path, "wb") as f:
            writer.write(f)
            
        return output_path
    except Exception as e:
        raise Exception(f"Rotate error: {str(e)}")
