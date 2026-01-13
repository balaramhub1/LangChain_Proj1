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

response_grok1 = model_grok1.invoke("Write a python function to calculate factorial of a number using recursion.")
print("Response from Grok Code Fast 1 model:")
print(response_grok1.content)