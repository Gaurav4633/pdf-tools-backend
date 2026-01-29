import camelot
import os
import shutil
import zipfile
from app.utils.file_utils import get_output_path

def convert_pdf_to_excel(file_path):
    """
    Converts PDF tables to Excel using Camelot.
    """
    try:
        # Camelot reads tables from PDF
        # flavor='lattice' works well for tables with lines
        # flavor='stream' works well for tables without lines (whitespace)
        tables = camelot.read_pdf(file_path, pages='all', flavor='lattice')
        
        if len(tables) == 0:
            tables = camelot.read_pdf(file_path, pages='all', flavor='stream')
        
        if len(tables) == 0:
             return None, "No tables detected in PDF"
        
        # Camelot exports to 'path' but appends suffixes like -page-1-table-1.xlsx
        # So we need to handle this.
        # We will create a temp directory to export to, then zip or move the result.
        
        # Create a temp dir for this export
        base_output_path = get_output_path(file_path, suffix="tables", ext="xlsx")
        output_dir = os.path.dirname(base_output_path)
        temp_export_dir = os.path.join(output_dir, os.path.splitext(os.path.basename(base_output_path))[0])
        os.makedirs(temp_export_dir, exist_ok=True)
        
        # Export tables to the temp dir
        # We pass a file path inside the temp dir, Camelot will append suffixes to it
        temp_file_base = os.path.join(temp_export_dir, "table.xlsx")
        tables.export(temp_file_base, f='excel')
        
        generated_files = os.listdir(temp_export_dir)
        
        if not generated_files:
            return None, "Camelot failed to generate output files"
            
        if len(generated_files) == 1:
            # If only one file, move it to the expected output path
            src = os.path.join(temp_export_dir, generated_files[0])
            shutil.move(src, base_output_path)
            shutil.rmtree(temp_export_dir)
            return base_output_path, None
        else:
            # Multiple tables found, zip them
            zip_output_path = get_output_path(file_path, suffix="tables", ext="zip")
            with zipfile.ZipFile(zip_output_path, 'w') as zipf:
                for root, dirs, files in os.walk(temp_export_dir):
                    for file in files:
                        file_path_on_disk = os.path.join(root, file)
                        zipf.write(file_path_on_disk, arcname=file)
            
            shutil.rmtree(temp_export_dir)
            return zip_output_path, None

    except Exception as e:
        return None, str(e)
