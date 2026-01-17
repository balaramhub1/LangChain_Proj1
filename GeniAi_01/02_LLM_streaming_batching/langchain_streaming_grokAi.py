'''
Script to demonstrate generating text using langchain with grok AI model.
'''

import langchain
import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_groq import ChatGroq

load_dotenv()
os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

model_grok1 = ChatGroq(model = "qwen/qwen3-32b")

print("Grok Model 1: ", model_grok1)
for chunk in model_grok1.stream("Write a python function to calculate factorial of a number using recursion."):
    print(chunk.content, end='', flush=True)
print("\n"+"#"*50)


model_grok2 = init_chat_model("groq:llama-3.1-8b-instant")

print("Grok Model 2: ", model_grok2)
for chunk in model_grok2.invoke("Write a short story on python."):
    print(chunk, end='.', flush=True)
print("\n"+"#"*50)
