from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()

def get_chat_model(api_key_name = "OPENAI_API_KEY"):
    '''
    created to return the chat model if multiple api keys exists in the env file 
    by default, the ChatOpenAI method will search for the api key in the env file with the name OPENAI_API_KEY
    '''
    return ChatOpenAI(model = "gpt-4o",
    api_key = os.getenv(api_key_name),
    temprature = 0)
    # temprature = 0 is the default value, it is the degree of randomness of the model's output
    # 0 is the most deterministic, 1 is the most random
    # 0.5 is a good balance between deterministic and random
    # 1 is the most random
    # 0 is the most deterministic
    # 1 is the most random

chat_model = get_chat_model() # leaving empty will use default api key, OPENAI_API_KEY

print(chat_model.invoke("What is the capital of France?"))
'''
this will return a response like this:
concent, response metadata, and the raw response
'''