from cmath import log
import json
from datetime import datetime

import requests

from rag import search
from utilities.utilities import log

def generate_time():
    return datetime.now()
def get_city_weather(city):
    try:
        url=f"https://wttr.in/{city}?format=3"
        response = requests.get(url,timeout=100)
        response.raise_for_status()  # Raise an exception for HTTP errors
        return response.text
    except requests.exceptions.RequestException:
        return "Unable to fetch current temperature. Please try again."

 # Search knowledge base       
def search_knowledge_base(query):
       results=search(query,3)
       blocks=[]
       log(f"Knowledge base search : {query}")
       for r in results:
             source= r['source']
             chunkid=r['chunk_id']
             chunktext=r['text']
             log(f"  {r['score']:.2f} - {source} #{chunkid}")
             header=f"{source} #{chunkid}"
             block=f"{header}\n{chunktext}"
             blocks.append(block)
       return "\n\n".joins.block

# TOOLS = [
#     {
#         "type": "function",
#         "function": {
#             "name": "generate_time",
#             "description": "Generates the current date and time.",
#             "parameters": {
#                 "type": "object",
#                 "properties": {},
#                 "required": []
#             },
#         },
#     },
#     {
#         "type": "function",
#         "function": {
#             "name": "get_city_weather",
#             "description": "Returns the current weather of a city using wttr",
#             "parameters": {
#                 "type": "object",
#                 "properties": {
#                     "city": {
#                         "type": "string",
#                         "description": "City to get the weather for"
#                     }
#                 },
#                 "required": ["city"]
#             },
#         },
#     },
#     {
#         "type": "function",
#         "function": {
#             "name": "search_knowledge_base",
#             "description": (
#                 "Searches the zorvex technologies company knowledge base: leave, medical, "
#                 "HR, RCA, hiring, travel expenses, and tech policies available. Use it for "
#                 "any question about company policies or documents. Return the most relevant "
#                 "passages with their source."
#             ),
#             "parameters": {
#                 "type": "object",
#                 "properties": {
#                     "query": {
#                         "type": "string",
#                         "description": "The user's question, rewritten as a short, self-contained search query"
#                     }
#                 },
#                 "required": ["query"]
#             }
#         }
#     }
# ]

# I am mapping the function name to the actual function so that I can call it later
FUNCTION_NAME_TO_FUNCTION_MAP={
    "generate_time": generate_time,
    "get_city_weather": get_city_weather,
    "search_knowledge_base": search_knowledge_base,
}

def run_tool_call(tool_call):
      
      func_name=tool_call.function.name
      func_args={}
      try:                    
                #I am using json.loads to convert the string representation of the arguments into a dictionary so that I can pass it to the function as keyword arguments
                func_args=json.loads(tool_call.function.arguments or "{}" )
                log(f"  🔧 {func_name} called with arguments {func_args }")
                 #I am using the function name to get the actual function from the FUNCTION_NAME_TO_FUNCTION_MAP dictionary so that I can call it
                fn=FUNCTION_NAME_TO_FUNCTION_MAP.get(func_name)
                #I am calling the function with the arguments and storing the result in a variable called result
                result=fn(**func_args)
                  
      except Exception as e: 
             result=f"Error while calling the function {func_name} with arguments {func_args}. Error: {str(e)}"
             log(f"     🪅 " "  {func_name} returned {result}")
      return result

