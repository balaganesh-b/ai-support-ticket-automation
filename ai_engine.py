from typing import Tuple
import json
import os

from dotenv import load_dotenv
from langchain.chat_models import ChatOpenAI
from langchain.schema import HumanMessage

load_dotenv()

SYSTEM_PROMPT = (
    "You are an assistant that classifies and responds to customer support tickets.\n"
    "You MUST reply only in JSON with the following keys: "
    "category, priority, draft_reply.\n"
    "category must be one of: Billing, Technical, Account, General.\n"
    "priority must be one of: Low, Medium, High, Critical.\n"
    "draft_reply must be a short, polite email-style reply.\n"
)

def _get_llm() -> ChatOpenAI:
    model_name = os.getenv("MODEL_NAME", "gpt-4.1-mini")
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is not set")
    return ChatOpenAI(model=model_name, temperature=0.3, api_key=api_key)

def analyze_ticket(subject: str, message: str) -> Tuple[str, str, str]:
    llm = _get_llm()
    user_prompt = f"Subject: {subject}\n\nMessage: {message}"
    messages = [HumanMessage(content=SYSTEM_PROMPT + "\n\n" + user_prompt)]
    response = llm(messages)
    try:
        data = json.loads(response.content)
        category = data.get("category", "General")
        priority = data.get("priority", "Medium")
        draft_reply = data.get("draft_reply", "Thank you for contacting support.")
        return category, priority, draft_reply
    except Exception:
        return "General", "Medium", "Thank you for contacting support. We will look into this issue."
