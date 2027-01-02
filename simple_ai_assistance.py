#Standard library imports
import os
from types import SimpleNamespace 

#Third party imports
from openai import OpenAI
from dotenv import load_dotenv

 #Local application imports 
from tools import TOOLS,run_tool_call
from utilities.utilities import log
from memory import list_chats,load_chats, save_chat


load_dotenv()  #Load environment variables from .env file like BASE_URL, API_KEY, and MODEL
client = OpenAI(
    base_url= os.getenv("BASE_URL"),
    api_key= os.getenv("API_KEY")
)
messages=[]

SYSTEM_MESSAGE =  {
    "role": "system",
    "content": """You are a helpful, humble assistant for Zorvex Technologies employees.
                Answer general questions (programming, science, advice)  from your own knowledge.Use get_current_time, get_city_weather and get_user_city only for the current time, the weather, or the user's city.
                For ANY question about Zorvex policies, benefits, leave, medical cover, HR, hiring, tech processes, incident reports or travel expenses, you MUST first call search_knowledge_base.
                Answer company questions ONLY from the text that search_knowledge_base returns.
                Do not use outside knowledge for company facts.
                After the answer, cite the source like (leave_policy.txt #3).
                Does use everywhere like (leave_policy.txt #3) even you dont use tool remember you need to use that to tell which tool i had used not everywhere you need to tell.
                If the returned text does not contain the answer, say exactly:
                I could not find this in the knowledge base.
                Keep answers under 100 words."""
   } 
messages= [SYSTEM_MESSAGE]
max_steps=3
chat_file_path=None
def stream_chat(msg):
    stream =  client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=msg,
        tools=TOOLS,
        stream= True
    )
    full_response=""
    tool_calls={}
    label_printed = False
    for chunk in stream:
        if not chunk.choices: continue
        delta=chunk.choices[0].delta
        if delta.content:
            # haar baar by assitant print hota rahega iss liye 1 baar print hone ke liye issko use kiye hai 
            if not label_printed:
                print("  👽 Assistant : ",end="",flush=True)
                label_printed = True
            print(delta.content,end="",flush=True)
            full_response +=delta.content
        if delta.tool_calls:
            for tc in delta.tool_calls or []:
                obj=tool_calls.setdefault(
                    tc.id,
                    SimpleNamespace(id=None,function=SimpleNamespace(name="",arguments=""))
                )
                if(tc.id):
                    obj.id=tc.id
                if(tc.function and tc.function.name):
                    obj.function.name+=tc.function.name
                if(tc.function and tc.function.arguments):
                    obj.function.arguments+=tc.function.arguments
    if label_printed:
        print("\n")  
    calls_list=[]
    for key in sorted(tool_calls):
        calls_list.append(tool_calls[key])         
    return full_response,calls_list
       

def build_tool_calls(tool_calls):
    # It converts the tool_calls list into a list of dictionaries for easier serialization

    payload=[]
    for tool_call in tool_calls:
        tool_call_dict = {
            "id": tool_call.id,
            "function": {
                "name": tool_call.function.name,
                "arguments": tool_call.function.arguments
            }
        }
        payload.append(tool_call_dict)
    return payload

# Print the saved chats as numbered list
def show_chats(chats):
    chat_number=1
    for chat in chats:
        title=chat["title"]
        count=chat["count"]
        updated=chat["updated"]

        print(f"{chat_number}.{title} - {count} messages (Last updated : {updated})")
        chat_number+=1
# Before starting the chat
existing_chats= list_chats()

if existing_chats:
    last_chat=existing_chats[0]
    answer = input(f"continue your last chat \"{last_chat['title']}\"?(y/n):")
    if answer=="y":
        data= load_chats(last_chat["path"])
        if data is not None:
            messages= [SYSTEM_MESSAGE]+data["messages"]
            chat_file_path=last_chat["path"]
            print(f"Resumed: {last_chat ['title']} ({len(data['messages'])} messages)")

            


# cHAT LOOPS START
while True:
    user_string = input("\n 😊 You: ")
    if user_string.lower() in ["quit", "exit","bye"]: 
        break
# Now user can also give commands like /new , /chats, /resume

    command= user_string.strip().lower()
    if command == "/new":
        messages=[SYSTEM_MESSAGE]
        chat_file_path=None
        print("Started a new chat and old one is still saved. ")
        continue
    if command == "/chats":
        chats=list_chats()
        if chats:
            show_chats(chats)
        else:
            print("No saved chats yet.")
        continue

    if command == "/resume":
        chats=list_chats()
        if not chats:
            print("No chats to resume.")
            continue
        show_chats(chats)
        choice = input("chat number to resume (Press Enter to cancel):")
        choice = choice.strip()
    
        if not choice: 
            continue
        if not choice.isdigit() or not (1<=int(choice)<=len(chats)):
            print("Invalid choice")
            continue
        picked_chat = chats[int(choice)-1]
        data=load_chats(picked_chat["path"])
        if data is None:
            print("Failed to load the chat.")
            continue
        messages=[SYSTEM_MESSAGE] + data["messages"]
        chat_file_path=picked_chat["path"]
        print(f"Resumed: {picked_chat['title']} ({len(data['messages'])} messages)")
        continue
    # if command == "delete":


    # Append the user's input to the conversation history
    messages.append({"role":"user","content":user_string})

# chained tool calling
    for step in range(max_steps):
        full_response,tool_calls=stream_chat(messages)
        # msg=stream.choices[0].delta
        if not tool_calls:
            break

        log(f"Step {step+1}: model requested {len(str(tool_calls))} tool calls")
        messages.append({
            "role":"assistant",
            "content":full_response,
            "tool_calls": build_tool_calls(tool_calls)
        })

        for tool_call in tool_calls:
            result=run_tool_call(tool_call)
            messages.append({"role":"tool", "tool_call_id":tool_call.id,"content":str(result)})
          
    else:
        fallback="We never reached towards the answer "
        messages.append({
                "role":"assistant",
                "content":fallback
            })
        print("Assistant :"+ fallback)
        chat_file_path= save_chat(chat_file_path,messages[1:])
        continue
    messages.append({
        "role":"assistant",
        "content": full_response
    })   
    chat_file_path=save_chat(chat_file_path,messages[1:])