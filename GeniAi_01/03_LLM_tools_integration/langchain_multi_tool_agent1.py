'''
Script to demonstrate multiple tool integration and create agent with LangChain

Getting response from agent in Two different ways:
1. Using invoke method
2. Using stream method
'''
import os
from dotenv import load_dotenv
import dotenv
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain.tools import tool
from langchain_tavily import TavilySearch

load_dotenv()

os.environ["TAVILY_API_KEY"] = dotenv.get_key(dotenv.find_dotenv(), "TAVILY_API_KEY")
os.environ["GROQ_API_KEY"] = dotenv.get_key(dotenv.find_dotenv(), "GROQ_API_KEY")
model_grok1 = init_chat_model("groq:qwen/qwen3-32b")

tavily_webSearch_tool1 = TavilySearch(
    max_results=5,
    topic="general"
)

@tool("calculator", description="Performs arithmetic calculations. Use this for any math problems.")
def calc(expression: str) -> str:
    """Evaluate mathematical expressions."""
    return str(eval(expression))

raw_response = tavily_webSearch_tool1.invoke("what are current AI news?")
print(raw_response)


agent_multi_tool = create_agent(
    model=model_grok1,
    tools=[tavily_webSearch_tool1.as_tool(), calc])

# Using invoke method to get response
'''response_multi_tool = agent_multi_tool.invoke({"messages":
                                                   [
                                                       {"role":"user",
                                                        "content":"What is the sum of 45 and 78? Also, find me the latest news on AI."}
                                                   ]
})


print("Response from Grok model with Multiple Tools:")
print(response_multi_tool["messages"][-1].content)
print("#"*50)
print("Total response is : ",response_multi_tool)
print("#"*50)
print(agent_multi_tool)
'''

print("#"*100)

# Using stream method to get response
user_input2 = "Can you calculate the product of 12 and 15? Also, search for recent advancements in renewable energy."
for step in agent_multi_tool.stream(
    {"messages": user_input2},
    stream_mode="values"
):
    print(step["messages"][-1].content, end="", flush=True)
    print("#"*100)
    #print(step["messages"][-1].pretty_print())

