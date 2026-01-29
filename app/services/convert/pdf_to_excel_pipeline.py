# app/services/convert/pdf_to_excel_pipeline.py
import os
from app.services.convert.pdf_to_word_service import convert_pdf_to_word
from app.services.convert.word_to_excel_service import convert_word_to_excel

def convert_pdf_to_excel_pipeline(pdf_path):
    # STEP 1: PDF → Word
    docx_path = convert_pdf_to_word(pdf_path)   # ✅ ONLY ONE ARG

    # STEP 2: Word → Excel
    xlsx_path = convert_word_to_excel(docx_path)

    return xlsx_path
