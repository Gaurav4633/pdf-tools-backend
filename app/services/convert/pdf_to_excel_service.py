from app.services.convert.camelot_service import convert_pdf_to_excel
from app.services.convert.detect_pdf import detect_tables

def process_pdf_to_excel(file_path):
    """
    Intelligent PDF to Excel conversion.
    1. Detect tables.
    2. If tables -> Camelot.
    3. Else -> Error (suggest Word conversion).
    """
    has_tables = detect_tables(file_path)
    
    if not has_tables:
        # Strict requirement: "If no tables -> return error suggesting PDF -> Word"
        raise ValueError("No tables detected in PDF. Try converting to Word instead.")
        
    output_path, error = convert_pdf_to_excel(file_path)
    if error:
        raise Exception(f"Camelot conversion failed: {error}")
        
    return output_path
