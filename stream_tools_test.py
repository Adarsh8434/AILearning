import os
from openai import OpenAI
from dotenv import load_dotenv
from tools import TOOLS
load_dotenv()
client= OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY"),
)
stream=client.chat.completions.create(
    model=os.getenv("MODEL"),
    messages=[{"role":"user","content":"what is the weather of jamshedpur"}],
    tools=TOOLS,
    STREAM=True
)
for chunks in stream:
    if not chunks.choices:
        continue
    delta=chunks.choice[0].delta
    if delta.tool_calls:
        print(delta.tool_calls,end="",flush=True)