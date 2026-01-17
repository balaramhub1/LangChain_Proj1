'''
Script to demonstrate middleware usage in LangChain to interact with a LLM model.
Summarization is triggered based on total number of messages in the thread.
'''
import os
from dotenv import load_dotenv
import dotenv
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain.agents.middleware import SummarizationMiddleware
from langgraph.checkpoint.memory import InMemorySaver
from langchain_core.messages import HumanMessage, SystemMessage


# Creating agent with message based summarization middleware

load_dotenv()
os.environ["GROQ_API_KEY"] = dotenv.get_key(dotenv.find_dotenv(), "GROQ_API_KEY")
model_grok1 = init_chat_model("groq:qwen/qwen3-32b")

agent1 = create_agent(
    model=model_grok1,
    checkpointer=InMemorySaver(),
    system_prompt="You are a helpful assistant.",
    middleware=[
        SummarizationMiddleware(
            model=model_grok1,
            trigger=("messages",10),
            keep=("messages",4)
        )]
)

# Create thread id for unique session

config = {"configurable":{"thread_id":"middleware_demo_001"}}

questions = [
    "what is 2 + 2?",
    "what is 10 * 5?",
    "what is 45 / 9?",
    "what is 12 - 4?",
    "what is the square root of 81?",
    "what is 15 % 4?"
]

for question in questions:
    response1 = agent1.invoke(
        {
            "messages":[
                HumanMessage(content=question)
            ]
        },
        config=config
    )

    print("Response from Grok model with Summarization Middleware:")
    print(response1)
    print("Length of messages in the thread: ", len(response1["messages"]))
    print("#"*100)


