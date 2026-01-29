from app.services.convert.libreoffice_service import convert_pdf_to_office

def convert_pdf_to_ppt(file_path):
    """
    Converts PDF to PPT (pptx) using LibreOffice.
    """
    return convert_pdf_to_office(file_path, "pptx")
