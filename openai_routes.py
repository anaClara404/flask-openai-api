from flask import Blueprint, request
from utils import make_response, make_error_response
from services_openai import get_openai_response

openai_bp = Blueprint("openai", __name__)

@openai_bp.route("/chat", methods=["POST"])
def chat():
    # recebe uma mensagem via POST e retorna a resposta da IA
    payload = request.get_json(silent=True)
    if not payload or "message" not in payload:
        return make_error_response("Requisição deve conter um campo 'message'", 400)

    user_message = payload["message"]

    try:
        ai_reply = get_openai_response(user_message)
        return make_response({"reply": ai_reply})
    except Exception as e:
        return make_error_response(f"Erro ao processar requisição: {str(e)}", 500)
