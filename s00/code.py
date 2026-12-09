import os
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
            stream=False,
            reasoning_effort="low",
            extra_body={"thinking": {"type": "enabled"}},
            max_tokens=8000
        )

        messages.append({"role":"assistant", "content":response.choices[0].message.content})

        return response.choices[0].message.content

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
        response_content = agent_loop(history, model_id)

        print(response_content)
        print()
        
            
