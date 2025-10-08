from flask import Blueprint, request
from utils import make_response, make_error_response, log_request, log_response
from services_openai import get_openai_response
from conversation_manager import conversation_manager

openai_bp = Blueprint("openai", __name__)

@openai_bp.route("/chat", methods=["POST"])
def chat():
    """
    POST /chat
    Body JSON:
    {
       "message": "texto do usuário",
       "conversation_id": "opcional-id",
       "model": "opcional-modelo",
       "temperature": 0.7,
       "max_tokens": 200,
       "timeout": 8.0,
       "start_new": false  # optional: se true cria/limpa conversa antes
    }
    """
    log_request("/chat")
    payload = request.get_json(silent=True)
    if not payload or "message" not in payload:
        log_response("/chat", 400, {"reason": "missing message"})
        return make_error_response("Requisição deve conter campo 'message'", 400)

    message = payload["message"]
    conv_id = payload.get("conversation_id")
    model = payload.get("model")
    temperature = payload.get("temperature")
    max_tokens = payload.get("max_tokens")
    timeout = payload.get("timeout")
    start_new = payload.get("start_new", False)
    optimize_for_cost = payload.get("optimize_for_cost", False)

    if conv_id and start_new:
        conversation_manager.clear(conv_id)

    # Se quiser otimizar custo automaticamente, escolha um modelo e limites mais baratos
    if optimize_for_cost and not model:
        # exemplo: escolha o modelo mais barato do mapa (simples)
        model = "gpt-3.5-turbo"

    # adiciona mensagem do usuário ao contexto (se houver conv_id)
    if conv_id:
        conversation_manager.add_user_message(conv_id, message)

    try:
        reply, tokens_used, cost = get_openai_response(
            user_message=message,
            conv_id=conv_id,
            model=model,
            temperature=temperature,
            max_tokens=max_tokens,
            timeout=timeout,
        )

        data = {
            "reply": reply,
            "tokens_used": tokens_used,
            "estimated_cost": cost,
            "conversation_id": conv_id,
        }
        log_response("/chat", 200, {"tokens_used": tokens_used, "est_cost": cost, "model": model})
        return make_response(data)

    except Exception as e:
        log_response("/chat", 500, {"error": str(e)})
        return make_error_response(f"Erro ao processar com OpenAI: {str(e)}", 500)


@openai_bp.route("/conversation/<conv_id>", methods=["GET"])
def get_conversation(conv_id):
    """Retorna o contexto atual da conversa e custo estimado"""
    log_request("/conversation/<id>")
    ctx = conversation_manager.get_context(conv_id)
    cost = conversation_manager.get_estimated_cost(conv_id)
    return make_response({"conversation": ctx, "estimated_cost": cost})


@openai_bp.route("/conversation/<conv_id>/clear", methods=["POST"])
def clear_conversation(conv_id):
    """Limpa o contexto da conversa"""
    log_request("/conversation/<id>/clear")
    conversation_manager.clear(conv_id)
    log_response("/conversation/<id>/clear", 200)
    return make_response({"message": "Conversa limpa", "conversation_id": conv_id})
