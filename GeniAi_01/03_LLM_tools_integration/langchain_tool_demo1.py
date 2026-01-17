'''
Script to demonstrate using LangChain to interact with a tool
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

'''response2 = model_grok2.invoke("Write an essay on APIs in 200 words")
print("Response from Grok model-2 :")
print(response2.content)
print("#"*50)'''

# Creating a weather tool
@tool
def weather_tool(location: str) -> str:
    """Get the current weather for a given location."""
    # For demonstration purposes, we'll return a static response.
    return f"The current weather in {location} is sunny with a temperature of 25°C."

# Now we need to bind the tool to the model
model_with_tool = model_grok1.bind_tools([weather_tool])
response3 = model_with_tool.invoke("What's the weather like in New York?")
print("Tool call details : ",response3.tool_calls)
print("Response from Grok model with Weather Tool:")
print(response3)
print("#"*50)
'''response4 = model_with_tool.invoke("Write a short note on APIs and also tell me the weather in San Francisco.")
print("Response from Grok model with Weather Tool:")
print(response4.content)
print("#"*50)'''

# Model generates tool calls based on user input
message1 = [{"role" : "user",
             "content":"Whats the weather in Los Angeles?"
             }]
llm_response1 = model_with_tool.invoke(message1)
message1.append(llm_response1)

# Execute the tool calls and get the final response
for tool_call in llm_response1.tool_calls:
    tool_response = weather_tool.invoke(tool_call)
    message1.append(tool_response)

# Pass the results back to the model to get the final answer
final_response1 = model_with_tool.invoke(message1)
print("Final Response from Grok model with Weather Tool:")
print(final_response1.content)
print("#"*50)
print(final_response1.text)
print("#"*50)
print(message1)