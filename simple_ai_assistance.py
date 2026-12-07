from openai import OpenAI
from dotenv import load_dotenv

import os

load_dotenv()  #Load environment variables from .env file like BASE_URL, API_KEY, and MODEL
client = OpenAI(
    base_url= os.getenv("BASE_URL"),
    api_key= os.getenv("API_KEY")
)
messages=[]
while True:
    user_string = input("\nYou: ")
    if user_string.lower() in ["quit", "exit","bye"]:
        break
     messages.append({"role":"user","content":user_string})
    response = client.chat.completions.create (
        model=os.getenv("MODEL"),
        messages=[
            {
                "role":"user",
                "content":user_string

            }
        ]
    )
    print("Assistant : " + response.choices[0].message.content)
 