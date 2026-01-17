'''
Scirpt to demonstrate how different LLM models appraoch the same prompt differently.
'''

import os

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
import dotenv
from langchain.tools import tool

load_dotenv()

os.environ["GROQ_API_KEY"] = dotenv.get_key(dotenv.find_dotenv(), "GROQ_API_KEY")
model_grok1 = init_chat_model("groq:qwen/qwen3-32b")
#model_grok2 = init_chat_model("groq", model="qwen/qwen3-32b")
model_grok2 = init_chat_model("groq:llama-3.1-8b-instant")

response1 = model_grok1.invoke("Write an essay on APIs in 200 words")
print("Response from Grok model-1 :")
print(response1.content)
print("#"*50)

response2 = model_grok2.invoke("Write an essay on APIs in 200 words")
print("Response from Grok model-2 :")
print(response2.content)
print("#"*50)