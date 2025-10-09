# Projeto 2 — Backend Flask Integrado com a OpenAI API

## Descrição
Esta é a segunda etapa do projeto, que expande o backend Flask criado anteriormente com integração à **OpenAI API**, permitindo que o sistema processe mensagens recebidas via POST e retorne respostas geradas por IA.

O backend é capaz de gerenciar conversas, otimizar custos de API, registrar logs detalhados de requisições e lidar com timeouts em chamadas longas.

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

