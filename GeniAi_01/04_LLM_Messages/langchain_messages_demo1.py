'''
Script to demonstrate details of messages passed to and received from LangChain chat models.
'''

import os
from dotenv import load_dotenv
import dotenv
from langchain.chat_models import init_chat_model

load_dotenv()
os.environ["GROQ_API_KEY"] = dotenv.get_key(dotenv.find_dotenv(), "GROQ_API_KEY")
model_grok1 = init_chat_model("groq:qwen/qwen3-32b")

response1 = model_grok1.invoke("Tell me some thing about sun, in 5 lines")
print("Response from Grok model:")
print(response1)
print("Type of Response is : ",type(response1))