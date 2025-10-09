from dotenv import load_dotenv
import os

load_dotenv()

# configs básicas
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
DEFAULT_MODEL = os.getenv("DEFAULT_MODEL", "gpt-4o-mini")
DEFAULT_MAX_TOKENS = int(os.getenv("DEFAULT_MAX_TOKENS", "200"))
DEFAULT_TEMPERATURE = float(os.getenv("DEFAULT_TEMPERATURE", "0.7"))
OPENAI_REQUEST_TIMEOUT = float(os.getenv("OPENAI_REQUEST_TIMEOUT", "10.0"))  # segundos
OPENAI_RETRY_COUNT = int(os.getenv("OPENAI_RETRY_COUNT", "2"))
OPENAI_RETRY_BACKOFF = float(os.getenv("OPENAI_RETRY_BACKOFF", "1.0"))  # segundos

# políticas de gerenciamento de contexto
CONTEXT_MAX_MESSAGES = int(os.getenv("CONTEXT_MAX_MESSAGES", "20"))  # número de mensagens a manter por conversa
CONTEXT_SUMMARY_THRESHOLD = int(os.getenv("CONTEXT_SUMMARY_THRESHOLD", "60"))  # (aplicação futura)

# estimativa de custo para o gpt-4.1-mini
MODEL_COST_PER_1K_TOKENS = {
    "gpt-4.1-mini": {
        "input": 0.0004,   # USD por 1K tokens de entrada
        "output": 0.0016,  # USD por 1K tokens de saída
    }
}

# caminho dos logs
LOG_FILE = os.getenv("LOG_FILE", "logs/api_requests.log")

# validação
if not OPENAI_API_KEY:
    raise ValueError("A variavel de ambiente OPENAI_API_KEY nao esta definida!")
