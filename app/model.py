from langchain.chat_models import init_chat_model
from app.config import MODEL

def get_model():
    # gpt-6-luna не принимает temperature/max_tokens — параметры задаются только те, что поддерживает модель
    return init_chat_model(MODEL, timeout=60)