# Web Application com Streamlit + Backend Flask Integrado com API da OpenAI

## Descrição
Este projeto integra um backend em Flask e uma interface web interativa em Streamlit, criando um sistema inteligente de chat com IA.
Ele se conecta à API oficial da OpenAI, processa mensagens de forma conversacional e mantém contexto entre as interações.

O projeto foi dividido em três etapas:

1. API RESTful em Flask (backend base)

2. Integração com a OpenAI API (geração de respostas inteligentes)

3. Interface em Streamlit (chat interativo, visual e reativo)

---

## Tecnologias
- Python 3.13
- Flask
- OpenAI API
- python-dotenv
- pytest

---

## Funcionalidades Principais

- Recebimento de mensagens via endpoint POST `/chat`.
- Integração com modelos da OpenAI com parâmetros configuráveis:
  - Modelo (`model`)
  - Temperatura (`temperature`)
  - Máximo de tokens (`max_tokens`)
  - Timeout (`timeout`)
- Gerenciamento de contexto de conversas com IDs únicos.
- Estimativa de custo das requisições de IA.
- Limpeza de contexto de conversas via endpoint `/conversation/<conversation_id>/clear`.
- Visualização do histórico de uma conversa via endpoint `/conversation/<conversation_id>`.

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

---

## Testes
#### Abra outro terminal para fazer os testes!


Enviar mensagem ao chatbot:
```bash
curl -s -X POST http://127.0.0.1:5000/chat -H "Content-Type: application/json" -d "{\"message\": \"Olá, IA!\", \"conversation_id\": \"user1\"}"


# 1. envia uma mensagem do usuário
# 2. retorna a resposta do modelo, tokens usados e custo estimado
# 3. cria ou continua a conversa com conversation_id
```

Consultar o contexto de uma conversa:
```bash
curl -s http://127.0.0.1:5000/conversation/user1

# retorna o histórico de mensagens da conversa e custo estimado até o momento
```

Limpar o contexto de uma conversa:
```bash
curl -s -X POST http://127.0.0.1:5000/conversation/user1/clear

# apaga todas as mensagens armazenadas no contexto da conversa indicada
```

