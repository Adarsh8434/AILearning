import os

from openai import OpenAI
from dotenv import load_dotenv   

load_dotenv()
client=OpenAI(
    base_url="BASE_URL",
    api_key="API_KEY"
)

EMBED_MODEL=os.getenv("EMBED_MODEL")
KB_FOLDER=os.getenv("KB_FOLDER")

