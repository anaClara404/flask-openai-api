import json
from app import create_app

def test_chat_endpoint(monkeypatch):
    app = create_app()
    client = app.test_client()

    def mock_openai_response(message):
        return f"Simulado: {message}"

    monkeypatch.setattr("services_openai.get_openai_response", mock_openai_response)

    response = client.post("/chat", json={"message": "qual o personagem principal do jrpg persona 3?"})
    assert response.status_code == 200

    data = json.loads(response.data)
    assert data["success"] is True
    assert "Simulado" in data["data"]["reply"]

