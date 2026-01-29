from flask import Blueprint, send_from_directory, current_app
import os

download_bp = Blueprint("download", __name__)

@download_bp.route("/download/<filename>", methods=["GET"])
def download_file(filename):
    output_dir = current_app.config["OUTPUT_FOLDER"]

    file_path = os.path.join(output_dir, filename)
    if not os.path.exists(file_path):
        return {"status": "error", "message": "File not found on server"}, 404

    return send_from_directory(
        output_dir,
        filename,
        as_attachment=True
    )
