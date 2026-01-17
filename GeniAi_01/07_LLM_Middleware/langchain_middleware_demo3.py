'''
Script to demonstrate summarization middleware usage in langchain
Summarization is triggered when fraction of Token count exceeds threshold.
'''

import os
from dotenv import load_dotenv
import dotenv
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain.agents.middleware import SummarizationMiddleware
from langchain_core.tools import tool
from langgraph.checkpoint.memory import InMemorySaver
from langchain_core.messages import HumanMessage, SystemMessage

load_dotenv()
os.environ["GROQ_API_KEY"] = dotenv.get_key(dotenv.find_dotenv(), "GROQ_API_KEY")
model_grok1 = init_chat_model("groq:qwen/qwen3-32b")


# Implementing Tool that returns long responses
@tool
def search_hotel(city: str) -> str:
    """Search hotels - returns long responses to user more tokens"""
    return f"""Hotels in {city}:
    1. Grand Plaza Hotel - city views, a rooftop pool, and dining options.
    2. City Lights Inn - stylish rooms, a fitness center, and a trendy bar.
    3. Riverside Resort - riverbank, spacious suites, a spa,kayaking and hiking.
    4. Heritage Hotel - contemporary amenities, located near popular attractions in {city}.
    5. Budget Stay - free Wi-Fi, and a complimentary breakfast, ideal for budget-conscious travelers.
    6. Luxury Suites - suites, a gourmet restaurant."""

# Creating agent with token based summarization middleware
agent1 = create_agent(
    model=model_grok1,
    checkpointer=InMemorySaver(),
    system_prompt="You are a helpful assistant.",
    tools=[search_hotel],
    middleware=[
        SummarizationMiddleware(
            model=model_grok1,
            trigger=("fraction",0.007), # 0.7% of tokens
            keep=("fraction",0.002) # keep 0.2% of tokens
        )]
)

# Create thread id for unique session
config = {"configurable":{"thread_id":"middleware_demo_token_234"}}

# Creating a token counter, assuming average token length of 4 characters
def token_counter(text: str) -> int:
    total_chars = sum(len(str(m.content)) for m in text)
    return total_chars // 4

cities = [ "New York", "Los Angeles", "Chicago", "Houston", "Phoenix", "Philadelphia" ]

for city in cities:
    response1 = agent1.invoke(
        {
            "messages":[
                HumanMessage(content=f"Can you search hotels in {city}?")
            ]
        },
        config=config
    )

    tokens = token_counter(response1["messages"])
    fraction = tokens/ 128000  # assuming model max tokens is 128k
    print(f"{city}: ~{tokens} tokens({fraction:.4%}), {len(response1["messages"])} messages")
    print(f"{(response1['messages'])}")
    print("#"*100)
