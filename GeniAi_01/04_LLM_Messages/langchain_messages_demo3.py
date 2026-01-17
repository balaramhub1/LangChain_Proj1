'''
Script to demonstrate a workign of detailed System Message to LLM
'''

import os
from dotenv import load_dotenv
import dotenv
from langchain.chat_models import init_chat_model
from langchain.messages import SystemMessage, HumanMessage

load_dotenv()
os.environ["GROQ_API_KEY"] = dotenv.get_key(dotenv.find_dotenv(), "GROQ_API_KEY")
model_grok1 = init_chat_model("groq:qwen/qwen3-32b")

messages = [
    SystemMessage(content="""You are a senior Python developer with expertise in web frameworks like Django and Flask.
                          Provide code examples and explain the reasoning. Be Concise but thorough in your explanation"""),
    HumanMessage(content="How to create a REST API?")]

response1 = model_grok1.invoke(messages)
print("Response from Grok model:")
print(response1.content)
print("#"*100)
print()
print("Type of Response is : ", type(response1))
print()