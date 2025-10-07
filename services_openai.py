import openai
import os

def get_openai_response(user_message: str) -> str:
    # se comunica com a api da OpenAI e retorna a resposta do modelo
    openai.api_key = os.getenv("OPENAI_API_KEY")

    if not openai.api_key:
        raise ValueError("Chave da API OpenAI não configurada")

    response = openai.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Você é um assistente útil e amigável."},
            {"role": "user", "content": user_message}
        ],
        temperature=0.7,
        max_tokens=200
    )

    return response.choices[0].message.content.strip()
