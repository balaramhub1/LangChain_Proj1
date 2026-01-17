'''
Script to demonstrate memory usage in a LangChain agent interacting with a LLM
'''

import os
from dotenv import load_dotenv
import dotenv
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langgraph.checkpoint.memory import InMemorySaver
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()
os.environ["GROQ_API_KEY"] = dotenv.get_key(dotenv.find_dotenv(), "GROQ_API_KEY")
os.environ["GEMINI_API_KEY"] = os.getenv("GEMINI_API_KEY")

model_grok1 = init_chat_model("groq:qwen/qwen3-32b")
gemini_model_1 = ChatGoogleGenerativeAI(model = "gemini-2.5-flash-lite")

agent_with_memory = create_agent(
    model=model_grok1,
    checkpointer=InMemorySaver(), # in-memory saver for agent memory
    system_prompt="You are a helpful assistant that remembers past interactions."
)


# Run with thread id
config={"configurable": {"thread_id": "thread_12345"}}

response1 = agent_with_memory.invoke({"messages:":[HumanMessage(content="hello, My name is Bond.")]}, config=config)
response2 = agent_with_memory.invoke({"messages:":[HumanMessage(content="What is my name?")]}, config=config)
print("Response from Grok model with Memory:")
print(response1)
print("#"*50)
print("Total response is : ", response2)


'''
To check memory retention, we will ask the agent again about the name.
But this cannot be verified here as the memory is in-memory and will be lost once the script ends.
In a persistent memory setup, the agent would remember the name "Bond" from the previous interaction
response2 = agent_with_memory.invoke({"messages:":[HumanMessage(content="What is my name?")]}, config=config)
print("Response from Grok model with Memory (2nd interaction):")
print(response2["messages"][-1].content)
print("#"*50)
print("Total response is : ",response2)
print("#"*50)

Best is to try it in Jupyter notebook to see the memory retention across multiple cells.
'''