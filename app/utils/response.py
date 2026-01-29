from flask import jsonify

def success_response(message="Success", data=None, status_code=200):
    response = {
        "status": "success",
        "message": message,
        "data": data
    }
    return jsonify(response), status_code

def error_response(message="Error", details=None, status_code=400):
    response = {
        "status": "error",
        "message": message,
        "details": details
    }
    return jsonify(response), status_code
