from langchain_openai import OpenAI
from dotenv import load_dotenv
import os 

load_dotenv()

def get_llm(api_key_name = "OPENAI_API_KEY"):
    '''
    created to return the llm if multiple api keys exists in the env file 
    by default, the OpenAI method will search for the api key in the env file with the name OPENAI_API_KEY
    '''
    return OpenAI(
        model = 'gpt-4o-mini',
        api_key = os.getenv(api_key_name)
    )

llm = get_llm()

# invoke method calls llm and returns response, simple
result = llm.invoke("What is the capital of France?")
print(result)