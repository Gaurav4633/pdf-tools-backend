import subprocess
import os
from pathlib import Path
from app.utils.file_utils import get_output_path


# ======================================================
# INTERNAL HELPER
# ======================================================
def _run_libreoffice(input_path, output_dir, out_format):
    """
    Run LibreOffice in headless mode safely
    """
    cmd = [
        "libreoffice",
        "--headless",
        "--nologo",
        "--nofirststartwizard",
        "--convert-to", out_format,
        input_path,
        "--outdir", output_dir
    ]

    result = subprocess.run(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=120
    )

    if result.returncode != 0:
        raise Exception(result.stderr.decode())


# ======================================================
# OFFICE → PDF  (Word / Excel / PPT)
# ======================================================
def convert_to_pdf(input_path):
    """
    Supported:
    - .doc  → .docx → pdf
    - .xls  → .xlsx → pdf
    - .ppt  → .pptx → pdf
    - .docx / .xlsx / .pptx → pdf

    ✅ FINAL PDF always saved in OUTPUT_FOLDER
    """

    # controlled final output path
    output_pdf_path = get_output_path(
        input_path,
        suffix="converted",
        ext="pdf"
    )

    output_dir = os.path.dirname(output_pdf_path)

    ext = Path(input_path).suffix.lower()
    filename = Path(input_path).stem

    intermediate_file = None

    # ---------- OLD FORMATS ----------
    if ext in [".doc", ".xls", ".ppt"]:
        format_map = {
            ".doc": "docx",
            ".xls": "xlsx",
            ".ppt": "pptx",
        }

        new_ext = format_map[ext]

        # step 1: old → new
        _run_libreoffice(input_path, output_dir, new_ext)

        intermediate_file = os.path.join(output_dir, f"{filename}.{new_ext}")
        if not os.path.exists(intermediate_file):
            raise Exception(f"Failed to convert {ext} to {new_ext}")

        # step 2: new → pdf
        _run_libreoffice(intermediate_file, output_dir, "pdf")

    # ---------- NEW FORMATS ----------
    elif ext in [".docx", ".xlsx", ".pptx"]:
        _run_libreoffice(input_path, output_dir, "pdf")

    else:
        raise Exception("Unsupported file format")

    # LibreOffice generates <filename>.pdf
    generated_pdf = os.path.join(output_dir, f"{filename}.pdf")

    if not os.path.exists(generated_pdf):
        raise Exception("PDF was not generated")

    # rename to controlled name
    os.rename(generated_pdf, output_pdf_path)

    # cleanup intermediate file
    if intermediate_file and os.path.exists(intermediate_file):
        try:
            os.remove(intermediate_file)
        except:
            pass

    return output_pdf_path


# ======================================================
# PDF → OFFICE (for PPT / Excel fallback only)
# NOTE: PDF → Word uses pdf2docx (NOT here)
# ======================================================
def convert_pdf_to_office(input_path, output_format):
    """
    PDF → pptx / xlsx

    ⚠️ PDF → Word NOT handled here
    """

    output_path = get_output_path(
        input_path,
        suffix=f"pdf_to_{output_format}",
        ext=output_format
    )

    output_dir = os.path.dirname(output_path)

    _run_libreoffice(input_path, output_dir, output_format)

    filename = os.path.splitext(os.path.basename(input_path))[0]
    generated = os.path.join(output_dir, f"{filename}.{output_format}")

    if not os.path.exists(generated):
        raise Exception("Output file was not created by LibreOffice")

    os.rename(generated, output_path)

    return output_path
