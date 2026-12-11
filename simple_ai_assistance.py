#Standard library imports
import os 

#Third party imports
from openai import OpenAI
from dotenv import load_dotenv

 #Local application imports 
from tools import TOOLS,run_tool_call
from utilities.utilities import log

load_dotenv()  #Load environment variables from .env file like BASE_URL, API_KEY, and MODEL
client = OpenAI(
    base_url= os.getenv("BASE_URL"),
    api_key= os.getenv("API_KEY")
)
messages=[]
messages.append(
   {
    "role": "system",
    "content": "Act like a very humble agent and respond always under 20 words"
   } 
)
max_steps=4
while True:
    user_string = input("\n😊You: ")
    if user_string.lower() in ["quit", "exit","bye"]:break
    messages.append({"role":"user","content":user_string})

# chained tool calling
    for step in range(max_steps):
        response = client.chat.completions.create (
                model=os.getenv("MODEL"),
                messages=messages,
                tools=TOOLS,
            ) 
        
        msg=response.choices[0].message
        messages.append({"role":"assistant","content":msg.content})
        
        if not msg.tool_calls: break
        log(f"Step {step+1}: model requested {len(msg.tool_calls)} tool calls")
        for tool_call in msg.tool_calls:
            result=run_tool_call(tool_call)
            messages.append({"role":"tool", "tool_call_id":tool_call.id,"content":str(result)})
          
    else:
        fallback="We never reached towards the answer "
        messages.append({
                "role":"assistant",
                "content":fallback
            })
        print("Assistant :"+ fallback)
        continue
       
        
    messages.append({"role":"assistant","content":msg.content})
    print("  👽Assistant : " + ( msg.content or "No response from the assistant." ))
 