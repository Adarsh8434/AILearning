import json
from openai import OpenAI
from dotenv import load_dotenv
import os   
from tools import TOOLS,FUNCTION_NAME_TO_FUNCTION_MAP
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
    user_string = input("\nYou: ")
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
            func_name=tool_call.function.name
            func_args={}
            try:
            #I am using json.loads to convert the string representation of the arguments into a dictionary so that I can pass it to the function as keyword arguments
                func_args=json.loads(tool_call.function.arguments or "{}" )
                log(f" 🔧 {func_name} called with arguments {func_args }")
                #I am using the function name to get the actual function from the FUNCTION_NAME_TO_FUNCTION_MAP dictionary so that I can call it
                fn=FUNCTION_NAME_TO_FUNCTION_MAP.get(func_name)
                #I am calling the function with the arguments and storing the result in a variable called result
                result=fn(**func_args)
              
            except Exception as e:
                result=f"Error while calling the function {func_name} with arguments {func_args}. Error: {str(e)}"
            log(f"   🪅 {func_name} returned {result}")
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
    print("  Assistant : " + ( msg.content or "No response from the assistant." ))
 