import os
import time
import openai
from concurrent.futures import ThreadPoolExecutor, TimeoutError as FutureTimeout
from config import (
    OPENAI_API_KEY,
    DEFAULT_MODEL,
    DEFAULT_MAX_TOKENS,
    DEFAULT_TEMPERATURE,
    OPENAI_REQUEST_TIMEOUT,
    OPENAI_RETRY_COUNT,
    OPENAI_RETRY_BACKOFF,
    MODEL_COST_PER_1K_TOKENS,
)
from conversation_manager import conversation_manager
from utils import logger

# cria cliente
client = openai.OpenAI(api_key=OPENAI_API_KEY)


def _call_openai_chat(messages, model, temperature, max_tokens):
    """Chamada direta à OpenAI: executada em thread para permitir timeout"""
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature,
        max_tokens=max_tokens,
    )
    return response


def _estimate_cost(model: str, tokens_used: int) -> float:
    """Calcula custo estimado baseado no modelo e tokens usados"""
    if model not in MODEL_COST_PER_1K_TOKENS:
        return 0.0

    price_info = MODEL_COST_PER_1K_TOKENS[model]
    input_cost = price_info.get("input", 0)
    output_cost = price_info.get("output", 0)

    # simplificação: assume metade tokens input / metade output
    input_tokens = tokens_used * 0.5
    output_tokens = tokens_used * 0.5

    cost = (input_tokens / 1_000_000) * input_cost + (output_tokens / 1_000_000) * output_cost
    return round(cost, 8)


def get_openai_response(
    user_message: str,
    conv_id: str = None,
    model: str = None,
    temperature: float = None,
    max_tokens: int = None,
    timeout: float = None,
):
    """
    Envia a conversa (contexto + user_message) à OpenAI com timeout e retry.
    Inclui cálculo de custo e logging detalhado.
    """
    model = model or DEFAULT_MODEL
    temperature = temperature if temperature is not None else DEFAULT_TEMPERATURE
    max_tokens = max_tokens or DEFAULT_MAX_TOKENS
    timeout = timeout or OPENAI_REQUEST_TIMEOUT

    # monta mensagens com contexto (se houver)
    messages = []
    if conv_id:
        ctx = conversation_manager.get_context(conv_id)
        messages.extend(ctx)
    messages.append({"role": "user", "content": user_message})

    attempt = 0
    last_exc = None

    while attempt <= OPENAI_RETRY_COUNT:
        attempt += 1
        start_time = time.time()
        try:
            with ThreadPoolExecutor(max_workers=1) as ex:
                future = ex.submit(_call_openai_chat, messages, model, temperature, max_tokens)
                response = future.result(timeout=timeout)

            # extrai conteúdo da resposta
            if hasattr(response, "choices"):
                assistant_text = response.choices[0].message.get("content") \
                    if hasattr(response.choices[0].message, "get") \
                    else response.choices[0].message.content
            else:
                assistant_text = response["choices"][0]["message"]["content"]

            # tokens usados
            tokens_used = 0
            if hasattr(response, "usage") and response.usage:
                try:
                    tokens_used = int(response.usage.total_tokens)
                except Exception:
                    tokens_used = int(response.get("usage", {}).get("total_tokens", 0))
            else:
                tokens_used = max(1, len(assistant_text.split()) // 2)

            # custo estimado
            cost = _estimate_cost(model, tokens_used)

            # atualiza contexto
            if conv_id:
                conversation_manager.add_user_message(conv_id, user_message)
                conversation_manager.add_assistant_message(conv_id, assistant_text)
                conversation_manager.add_estimated_cost(conv_id, model, tokens_used)

            elapsed = round(time.time() - start_time, 3)
            logger.info(
                f"[OpenAI] OK | model={model} | tokens={tokens_used} | cost≈${cost:.6f} | "
                f"time={elapsed}s | attempt={attempt}"
            )

            return assistant_text, tokens_used, cost

        except FutureTimeout:
            last_exc = TimeoutError(f"Timeout após {timeout}s")
            logger.warning(f"[OpenAI] Timeout (tentativa {attempt})")
        except Exception as e:
            last_exc = e
            logger.warning(f"[OpenAI] Falha tentativa {attempt}: {e}")

        # aguarda antes do retry
        if attempt <= OPENAI_RETRY_COUNT:
            time.sleep(OPENAI_RETRY_BACKOFF * attempt)

    # todas tentativas falharam
    logger.error(f"[OpenAI] Erro final após {attempt-1} tentativas: {last_exc}")
    raise last_exc
