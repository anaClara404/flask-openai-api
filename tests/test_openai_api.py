import json
from app import create_app

def test_chat_endpoint_with_conversation(monkeypatch):
    app = create_app()
    client = app.test_client()

    # monkeypatch do serviço para não chamar a OpenAI real
    def fake_get_openai_response(user_message, conv_id=None, model=None, temperature=None, max_tokens=None, timeout=None):
        # simula resposta e tokens/usado/custo
        return (f"Simulado: {user_message}", 10, 0.0001)

    monkeypatch.setattr("services_openai.get_openai_response", fake_get_openai_response)

    # iniciar conversa
    conv_id = "test123"
    r1 = client.post("/chat", json={"message": "Olá", "conversation_id": conv_id, "start_new": True})
    assert r1.status_code == 200
    data1 = json.loads(r1.data)
    assert data1["success"] is True
    assert "Simulado" in data1["data"]["reply"]

    # obter contexto
    r2 = client.get(f"/conversation/{conv_id}")
    assert r2.status_code == 200
    data2 = json.loads(r2.data)
    assert data2["data"]["conversation"][0]["role"] == "user"
    assert data2["data"]["estimated_cost"] >= 0.0
