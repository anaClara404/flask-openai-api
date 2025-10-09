import streamlit as st
from openai import OpenAI
import os
import datetime
import json

# inicializa o estado da sessão
if "messages" not in st.session_state:
    st.session_state.messages = []

# inicializa o cliente OpenAI
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# configs iniciais da página
st.set_page_config(page_title="Chat com IA", page_icon="💬", layout="centered")

# sidebar
st.sidebar.header("⚙️ Configurações do Modelo")

temperature = st.sidebar.slider(
    "Temperatura (criatividade)",
    min_value=0.0,
    max_value=1.5,
    value=float(os.getenv("DEFAULT_TEMPERATURE", 0.7)),
    step=0.1,
    help="Valores mais baixos deixam as respostas mais objetivas; mais altos, mais criativas."
)


st.title("💬 Chat Interativo com IA")

# botão para limpar o histórico
if st.button("🧹 Limpar histórico"):
    st.session_state.messages = []
    st.rerun()  # Recarrega o app para limpar a tela

# converte o histórico para JSON
if st.session_state.messages:
    export_data = json.dumps(st.session_state.messages, indent=2, ensure_ascii=False)

    # botao de download json
    st.download_button(
        label="💾 Baixar conversa (JSON)",
        data=export_data,
        file_name="conversa.json",
        mime="application/json"
    )
    # botao de download txt
    st.download_button(
        label="📝 Baixar conversa (TXT)",
        data="\n\n".join(
            [f"{m['role'].upper()}: {m['content']}" for m in st.session_state.messages]
        ),
        file_name="conversa.txt",
        mime="text/plain"
    )

# inicializa o histórico de mensagens no session_state
if "messages" not in st.session_state:
    st.session_state.messages = []

# exibe mensagens anteriores
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Digite sua mensagem..."):
    # add mensagem do usuário no histórico
    st.session_state.messages.append({"role": "user", "content": prompt})

    # mostra a mensagem do usuário
    with st.chat_message("user"):
        st.markdown(prompt)

    # resposta do modelo
    with st.chat_message("assistant"):
        response = client.chat.completions.create(
            model=os.getenv("OPENAI_MODEL", "gpt-4.1-mini"),
            messages=st.session_state.messages,
            temperature=temperature
        )
        answer = response.choices[0].message.content
        st.markdown(answer)

    # armazena resposta no histórico
    st.session_state.messages.append({"role": "assistant", "content": answer})
