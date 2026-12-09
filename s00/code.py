import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

model_id = os.environ.get('MODEL_ID')
if not model_id:
    raise ValueError('请在 .env 中配置 MODEL_ID')

client = OpenAI(
    api_key = os.environ.get('API_KEY'),
    base_url = os.environ.get('MODEL_BASE_URL')
)

response = client.chat.completions.create(
    model=model_id,
    messages=[
        {"role": "system", "content": "you are a helpful assistant"},
        {"role": "user", "content": "hello, introduce yourself"}
    ],
    stream=True,
    reasoning_effort="low",
    extra_body={"thinking": {"type": "enabled"}},
)

for chunk in response:
    if chunk.choices:
        print(chunk.choices[0].delta.content or '', end='', flush=True)
print()
