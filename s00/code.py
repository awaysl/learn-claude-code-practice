import os
from random import choices
from sys import exception

from dotenv import load_dotenv
from openai import OpenAI
from openai.types.chat import ChatCompletionMessageParam

load_dotenv()

model_id = os.environ.get('MODEL_ID')
if not model_id:
    raise ValueError('请在 .env 中配置 MODEL_ID')

client = OpenAI(
    api_key = os.environ.get('API_KEY'),
    base_url = os.environ.get('MODEL_BASE_URL')
)

def agent_loop(messages: list["ChatCompletionMessageParam"], model: str):
    while True:
        
        response = client.chat.completions.create(
            model=model,
            messages=messages,
            stream=True,
            reasoning_effort="low",
            extra_body={"thinking": {"type": "enabled"}},
            max_tokens=8000
        )

        parts: list[str] = []

        for chunk in response:
            if chunk.choices[0]:
                text = chunk.choices[0].delta.content
                if text is not None:
                    parts.append(text)
                    print(text or "", end="", flush=True)

        full_content = "".join(parts)
        messages.append({"role":"assistant", "content":full_content})

        return


if __name__ == "__main__":
    print("S00 start")
    print("Enter a question, press enter to send, enter q to quit")

    history: list["ChatCompletionMessageParam"] = []
    while True:
        try:
            query = input("\001\033[36m\002s01 >> \001\033[0m\002")
        except (EOFError, KeyboardInterrupt):
            break

        if not query.strip():
            continue
        if query.strip().lower() in ("q", "quit"):
            break

        history.append({"role":"user", "content":query.strip()})
        agent_loop(history, model_id)
        
        print()
        
            
