from fastapi import FastAPI
from pydantic import BaseModel
from langchain_anthropic import ChatAnthropic
from langchain_core.messages import HumanMessage, SystemMessage
from dotenv import load_dotenv
from os import getenv
from config import MODEL, SYSTEM_PROMPT
import uvicorn

load_dotenv()

app = FastAPI()

llm = ChatAnthropic(
    model=MODEL,
    api_key=getenv("ANTHROPIC_API_KEY")
)


class ChatRequest(BaseModel):
    messages: list


@app.post("/v1/chat/completions")
def chat(req: ChatRequest):
    user_msg = req.messages[-1]["content"]

    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(content=user_msg)
    ]

    response = llm.generate(messages=[messages])
    answer = response.generations[0][0].text

    return {
        "id": "claude-backend-1",
        "object": "chat.completion",
        "model": MODEL,
        "choices": [
            {
                "index": 0,
                "message": {
                    "role": "assistant",
                    "content": answer
                },
                "finish_reason": "stop"
            }
        ]
    }


def main():
    uvicorn.run(app, host="0.0.0.0", port=8000)


if __name__ == "__main__":
    main()
