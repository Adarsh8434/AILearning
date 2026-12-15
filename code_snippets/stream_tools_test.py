import os
from types import SimpleNamespace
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
calls={}
for chunks in stream:
    if not chunks.choices:
        continue
    delta=chunks.choice[0].delta
    for tc in delta.tool_calls or []:
        obj=calls.setdefault(
            tc.id,
            SimpleNamespace(id=None, function=SimpleNamespace(name="",arguments="")),
        )
        if tc.id:
            obj.id=tc.id
        if tc.function and tc.function.name:
            obj.function.name+=tc.function.name
        if tc.function and tc.function.arguments:
            obj.function.arguments+=tc.function.arguments
calls_list=[]
for key in sorted(calls):
    calls_list.append(calls[key])
            