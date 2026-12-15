
import os
from openai import OpenAI
from dotenv import load_dotenv

from tools import TOOLS, run_tool_call
load_dotenv()  # Load environment variables from .env file like BASE_URL, API_KEY, and MODEL

client=OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

stream =client.chat.completions.create(
    model=os.getenv("MODEL"),
    messages=[{"role":"user","content":"Explain the difference between supervised and unsupervised learning in machine learning.  in 100 words"}],
    tools=TOOLS,
    stream=True,
)
full_response=""
for chunks in stream:
    if not chunks.choices:
        continue
    piece=(chunks.choices[0].delta.content) 
    if piece:
        print(piece,end="",flush=True)
        full_response += piece

print("\n\nFull respone:\n",full_response)