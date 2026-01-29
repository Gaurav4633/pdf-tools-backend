from PyPDF2 import PdfReader, PdfWriter
from app.utils.file_utils import get_output_path
import os

def split_pdf(file_path, page_ranges=None):
    """
    Splits a PDF file.
    If page_ranges is None, splits every page into a separate file.
    page_ranges can be a list of tuples like [(0, 2), (3, 5)] (0-indexed).
    """
    reader = PdfReader(file_path)
    output_files = []
    
    try:
        if page_ranges:
            for idx, (start, end) in enumerate(page_ranges):
                writer = PdfWriter()
                # Ensure bounds
                start = max(0, int(start))
                end = min(len(reader.pages), int(end))
                
                if start >= end:
                    continue

                for i in range(start, end):
                    writer.add_page(reader.pages[i])
                    
                output_path = get_output_path(file_path, suffix=f"split_{idx+1}")
                with open(output_path, "wb") as f:
                    writer.write(f)
                output_files.append(output_path)
        else:
            # Split all pages
            for i, page in enumerate(reader.pages):
                writer = PdfWriter()
                writer.add_page(page)
                output_path = get_output_path(file_path, suffix=f"page_{i+1}")
                with open(output_path, "wb") as f:
                    writer.write(f)
                output_files.append(output_path)
                
        return output_files
    except Exception as e:
        raise Exception(f"Split error: {str(e)}")
