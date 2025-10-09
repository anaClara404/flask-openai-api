import logging
from flask import jsonify, request
from datetime import datetime, timezone

# configurar logging (arquivo e console)
logger = logging.getLogger("flask_openai_api")
logger.setLevel(logging.DEBUG)

# handler console
if not logger.handlers:
    ch = logging.StreamHandler()
    ch.setLevel(logging.DEBUG)
    formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s"
    )
    ch.setFormatter(formatter)
    logger.addHandler(ch)


def make_response(data, status_code=200):
    return jsonify({"success": True, "data": data}), status_code


def make_error_response(message, status_code=400):
    return jsonify({"success": False, "error": message}), status_code


def log_request(endpoint: str, extra: dict = None):
    """log básico de requisição incoming"""
    info = {
        "time": datetime.now(timezone.utc).isoformat(),
        "client_ip": request.remote_addr,
        "method": request.method,
        "path": request.path,
    }
    if extra:
        info.update(extra)
    logger.info(f"REQ {endpoint} - {info}")


def log_response(endpoint: str, status: int, extra: dict = None):
    info = {
        "time": datetime.now(timezone.utc).isoformat(),
        "status": status,
    }
    if extra:
        info.update(extra)
    logger.info(f"RESP {endpoint} - {info}")

