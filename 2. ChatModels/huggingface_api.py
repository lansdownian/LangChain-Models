# flow is almost same to the other chat model code files
from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
from dotenv import load_dotenv
import os

load_dotenv()

# we create an llm instance which takes model from huggingface
# llm can be called from huggingface via either repo id 
# OR model 
# OR endpoint_url (user's own endpoint)

llm = HuggingFaceEndpoint(
    repo_id="meta-llama/Llama-3.1-8B-Instruct",
    task="text-generation",
    max_new_tokens=512,
    huggingfacehub_api_token=os.getenv("HUGGINGFACEHUB_ACCESS_TOKEN"),

    # optional: provider="auto",
)
# task is the task that the model will perform
# text-generation is the task that the model will perform


huggingface_chat_model = ChatHuggingFace(llm = llm)

print(huggingface_chat_model.invoke("What is the capital of France?"))