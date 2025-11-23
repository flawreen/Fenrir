from dotenv import load_dotenv
from os import getenv

load_dotenv()

MODEL = getenv("ANTHROPIC_MODEL")
SYSTEM_PROMPT = "You are my personal assistant for computer science. Answer concisely and to the point. Do not ask follow-up questions."
