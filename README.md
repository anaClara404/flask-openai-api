# Projeto 2 — Backend Flask Integrado com a OpenAI API

## Descrição
Expansão do projeto 1, integrando a API da OpenAI para permitir conversas inteligentes via endpoint `/chat`.

---

## Tecnologias
- Python 3.13
- Flask
- OpenAI API
- python-dotenv
- pytest

---

## Instalação
```bash
git clone <repo>                # clona o repositório
cd flask_openai_api             # navega até o diretório do projeto
python -m venv .venv            # cria o ambiente virtual
.venv\Scripts\activate          # ativa o ambiente virtual
pip install -r requirements.txt #instala as dependências
```

## Execução
```bash
python app.py   # inicia o server
```
Teste a API:
```bash
curl -X POST -H "Content-Type: application/json" -d "{\"message\": \"Olá\"}" http://127.0.0.1:5000/chat
```
