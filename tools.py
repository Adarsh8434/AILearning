from datetime import datetime

import requests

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
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "generate_time",
            "description" : "Generates the current date and time.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            },
        },
    },
    {
        "type":"function",
        "function":{
            "name": "get_city_weather",
            "description": "Returns the current weather of a city using wttr",
            "parameters":{
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "City to get the weather for"
                    }
                },
                "required": ["city"]
            },
        },
    }
]
# I am mapping the function name to the actual function so that I can call it later
FUNCTION_NAME_TO_FUNCTION_MAP={
    "generate_time": generate_time,
    "get_city_weather": get_city_weather
}