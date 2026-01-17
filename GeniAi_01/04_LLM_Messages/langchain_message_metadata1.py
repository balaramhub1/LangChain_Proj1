'''
Script to demonstrate details of message metadata in LangChain with Ollama models.
'''
import os
from dotenv import load_dotenv
import dotenv
from langchain.chat_models import init_chat_model
from langchain.messages import SystemMessage, HumanMessage

load_dotenv()
os.environ["GROQ_API_KEY"] = dotenv.get_key(dotenv.find_dotenv(), "GROQ_API_KEY")
model_grok1 = init_chat_model("groq:qwen/qwen3-32b")

human_msg1 = HumanMessage(
    content="Hello",
    name="John Doe",
    id="msg-001",
    metadata={"importance": "high", "topic": "OOP Concepts"})

response1 = model_grok1.invoke([human_msg1])
print("Response from Grok model:")
print(response1.content)
print("#"*100)
print()
print("Type of Response is : ", type(response1))
print("Metadata Details : ")
print(response1.usage_metadata)