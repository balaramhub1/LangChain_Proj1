'''
Script to connect with Gemini AI using LangChain and generate a response.
'''

from langchain.chat_models import init_chat_model
from langchain_google_genai import ChatGoogleGenerativeAI
import os
from dotenv import load_dotenv

load_dotenv()
os.environ["GEMINI_API_KEY"] = os.getenv("GEMINI_API_KEY")

gemini_model_1 = ChatGoogleGenerativeAI(model = "gemini-2.5-flash-lite")
print("Model 1 : ",gemini_model_1)

for chunk in gemini_model_1.stream("write me a essay about the benefits of using LangChain for building AI applications."):
    print(chunk.content, end='.', flush=True)
print("\n"+"#"*50)


gemini_model_2 = init_chat_model("gemini-2.5-flash-lite")
print("Model 2 : ",gemini_model_2)

for chunk in gemini_model_2.stream("write me a essay about the benefits of using Langgraph for building AI applications."):
    print(chunk.text, end='.', flush=True)
print("\n"+"#"*50)