'''
Script to demonstrate using LangChain to interact with a local Ollama model
Create a tool and bind it to the model.
'''
import os
from dotenv import load_dotenv
import dotenv
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain.tools import tool

load_dotenv()

# Creating a weather tool
@tool
def weather_tool(location: str) -> str:
    """Get the current weather for a given location."""
    # For demonstration purposes, we'll return a static response.
    return f"The current weather in {location} is sunny with a temperature of 25°C."

os.environ["GROQ_API_KEY"] = dotenv.get_key(dotenv.find_dotenv(), "GROQ_API_KEY")
model_grok1 = init_chat_model("groq:qwen/qwen3-32b")

agent1 = create_agent(model_grok1, tools=[weather_tool],system_prompt="You are a helpful assistant.")

response1 = agent1.invoke(
    {
        "messages":[
            {"role":"user",
             "content":"What's the weather in Seattle?"}
        ]
    })

print("Response from Grok model with Weather Tool:")
print(response1["messages"][-1].content)
print("#"*50)
print("Total response is : ",response1)
print("#"*50)
print(agent1)