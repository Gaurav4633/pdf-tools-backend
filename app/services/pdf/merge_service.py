from PyPDF2 import PdfMerger
from app.utils.file_utils import get_output_path

def merge_pdfs(file_paths):
    """
    Merges a list of PDF files into a single PDF.
    """
    merger = PdfMerger()
    
    try:
        for path in file_paths:
            merger.append(path)
            
        output_path = get_output_path("merged.pdf", suffix="merged")
        merger.write(output_path)
        return output_path
    except Exception as e:
        raise Exception(f"Merge error: {str(e)}")
    finally:
        merger.close()
