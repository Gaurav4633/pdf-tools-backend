import subprocess
import os
from app.utils.file_utils import get_output_path

def compress_pdf(file_path, power=2):
    """
    Compresses PDF using Ghostscript.
    power: 0=default, 1=prepress, 2=printer, 3=ebook, 4=screen
    """
    quality = {
        0: '/default',
        1: '/prepress',
        2: '/printer',
        3: '/ebook',
        4: '/screen'
    }
    
    gs_quality = quality.get(power, '/ebook')
    output_path = get_output_path(file_path, suffix="compressed")
    
    cmd = [
        'gs',
        '-sDEVICE=pdfwrite',
        '-dCompatibilityLevel=1.4',
        f'-dPDFSETTINGS={gs_quality}',
        '-dNOPAUSE',
        '-dQUIET',
        '-dBATCH',
        f'-sOutputFile={output_path}',
        file_path
    ]
    
    try:
        result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if result.returncode != 0:
             raise Exception(f"Ghostscript compression failed: {result.stderr.decode()}")
             
        if not os.path.exists(output_path):
             raise Exception("Output file was not created by Ghostscript")
             
        return output_path
    except Exception as e:
        raise Exception(f"Compression error: {str(e)}")
