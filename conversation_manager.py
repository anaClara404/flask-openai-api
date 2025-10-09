from typing import Dict, List, Any
from config import CONTEXT_MAX_MESSAGES, MODEL_COST_PER_1K_TOKENS
import threading

_lock = threading.Lock()

class ConversationManager:
    # gerencia conversas em memória: mensagens e custo acumulado (estimado)

    def __init__(self):
        # dict: conv_id -> {"messages": [{"role": "...","content":"..."}], "estimated_cost": float}
        self._store: Dict[str, Dict[str, Any]] = {}

    def ensure(self, conv_id: str):
        with _lock:
            if conv_id not in self._store:
                self._store[conv_id] = {"messages": [], "estimated_cost": 0.0}

    def add_user_message(self, conv_id: str, content: str):
        self.ensure(conv_id)
        with _lock:
            self._store[conv_id]["messages"].append({"role": "user", "content": content})
            self._trim(conv_id)

    def add_assistant_message(self, conv_id: str, content: str):
        self.ensure(conv_id)
        with _lock:
            self._store[conv_id]["messages"].append({"role": "assistant", "content": content})
            self._trim(conv_id)

    def get_context(self, conv_id: str) -> List[Dict[str, str]]:
        self.ensure(conv_id)
        return list(self._store[conv_id]["messages"])

    def clear(self, conv_id: str):
        with _lock:
            self._store[conv_id] = {"messages": [], "estimated_cost": 0.0}

    def _trim(self, conv_id: str):
        msgs = self._store[conv_id]["messages"]
        if len(msgs) > CONTEXT_MAX_MESSAGES:
            # simples: remove as mensagens mais antigas (por par roles)
            # estratégia simples de otimização de custo
            excess = len(msgs) - CONTEXT_MAX_MESSAGES
            del msgs[0:excess]

    def add_estimated_cost(self, conv_id: str, model: str, tokens: int):
        self.ensure(conv_id)
        rate = MODEL_COST_PER_1K_TOKENS.get(model, 0.0)
        cost = rate * (tokens / 1000.0)
        with _lock:
            self._store[conv_id]["estimated_cost"] += cost
        return cost

    def get_estimated_cost(self, conv_id: str) -> float:
        self.ensure(conv_id)
        return self._store[conv_id]["estimated_cost"]

# instância global
conversation_manager = ConversationManager()
