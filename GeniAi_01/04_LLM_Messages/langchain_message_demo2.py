'''
Script to demonstrate message types and structures when interacting with LangChain chat models.
'''

import os
from dotenv import load_dotenv
import dotenv
from langchain.chat_models import init_chat_model
from langchain.messages import SystemMessage, HumanMessage, AIMessage

load_dotenv()
os.environ["GROQ_API_KEY"] = dotenv.get_key(dotenv.find_dotenv(), "GROQ_API_KEY")
model_grok1 = init_chat_model("groq:qwen/qwen3-32b")


# Example 1
messages = [
    SystemMessage(content="You are a expert Python Programmer."),
    HumanMessage(content="Explain the concept of decorators in Python, in 5 lines.")]

response1 = model_grok1.invoke(messages)
print("Response from Grok model:")
print(response1.content)
print("#"*100)
print()
print("Type of Response is : ", type(response1))
print()
print("Messages sent to the model:")
print(messages)


# Example 2
messages2 = [
    SystemMessage(content="You are a expert Data Scientist."),
    HumanMessage(content="What is the difference between supervised and unsupervised learning?")]

response2 = model_grok1.invoke(messages2)
print("Response from Grok model:")
print(response2.content)
print("#"*100)
print()
print("Type of Response is : ", type(response2))
print()