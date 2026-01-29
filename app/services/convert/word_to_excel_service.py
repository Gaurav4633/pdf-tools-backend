from docx import Document
import pandas as pd
import os

def convert_word_to_excel(docx_path, output_dir=None):
    if output_dir is None:
        output_dir = os.path.dirname(docx_path)

    document = Document(docx_path)
    tables = document.tables

    if not tables:
        raise Exception("No tables found in Word document")

    excel_path = os.path.join(
        output_dir,
        os.path.splitext(os.path.basename(docx_path))[0] + ".xlsx"
    )

    writer = pd.ExcelWriter(excel_path, engine="openpyxl")

    for idx, table in enumerate(tables):
        data = []
        for row in table.rows:
            data.append([cell.text.strip() for cell in row.cells])

        df = pd.DataFrame(data)
        df.to_excel(writer, sheet_name=f"Table_{idx+1}", index=False)

    writer.close()

    if not os.path.exists(excel_path):
        raise Exception("XLSX not created")

    return excel_path
