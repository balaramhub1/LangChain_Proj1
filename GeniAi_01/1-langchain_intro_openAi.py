'''
Introduction on LangChain
generating text using OpenAi LLM gpt-5 using init_chat_model and ChatOpenAI
'''

import langchain
import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_openai import ChatOpenAI

print("Version of Langchain : ", langchain.__version__)

# Load environment variables from .env file
load_dotenv()

os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")
os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")
os.environ["GEMINI_API_KEY"] = os.getenv("GEMINI_API_KEY")

openAi_model = init_chat_model("gpt-5")
print(openAi_model)

response1 = openAi_model.invoke("write me a essay about the benefits of using LangChain for building AI applications.")
print(response1)


openAi_model2 = ChatOpenAI(model="gpt-5")
response_openai2 = openAi_model2.invoke("Hello, how are you ?")
print(response_openai2)

grokAi_model = init_chat_model("gpt-5")
print(grokAi_model)

response2 = grokAi_model.invoke("write me a essay about the benefits of using LangChain for building AI applications.")
print(response2)