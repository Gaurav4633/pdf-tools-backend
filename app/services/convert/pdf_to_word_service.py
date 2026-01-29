import os
from pdf2docx import Converter
from app.utils.file_utils import get_output_path


def convert_pdf_to_word(input_pdf_path):
    """
    Convert PDF → DOCX using pdf2docx (text-based PDFs)
    Output will ALWAYS be saved in OUTPUT_FOLDER
    """

    # 🔥 ALWAYS use OUTPUT_FOLDER
    output_docx_path = get_output_path(
        input_pdf_path,
        suffix="pdf_to_word",
        ext="docx"
    )

    try:
        converter = Converter(input_pdf_path)
        converter.convert(output_docx_path, start=0, end=None)
        converter.close()

        if not os.path.exists(output_docx_path):
            raise Exception("DOCX file was not created")

        return output_docx_path

    except Exception as e:
        raise Exception(f"PDF to Word conversion failed: {str(e)}")
