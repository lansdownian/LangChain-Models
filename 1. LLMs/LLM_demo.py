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
        api_key = os.getenv(api_key_name), 
        temprature = 0
        # temprature = 0 is the default value, it is the degree of randomness of the model's output
        # 0 is the most deterministic, 1 is the most random
        # 0.5 is a good balance between deterministic and random
        # 1 is the most random
        # 0 is the most deterministic
        # 1 is the most random
    )

llm = get_llm()

# invoke method calls llm and returns response, simple
result = llm.invoke("What is the capital of France?")
print(result)