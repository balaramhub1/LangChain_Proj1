'''
Script to demonstrate Human in Loop middleware with LangChain.
When the model is uncertain, it prompts for human intervention.
Here we Edit the email content by User interruption before sending.
'''
import os
from dotenv import load_dotenv
import dotenv
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain_core.tools import tool
from langgraph.checkpoint.memory import InMemorySaver
from langchain_core.messages import HumanMessage, SystemMessage
from langchain.agents.middleware import HumanInTheLoopMiddleware

from langgraph.types import Command

load_dotenv()
os.environ["GROQ_API_KEY"] = dotenv.get_key(dotenv.find_dotenv(), "GROQ_API_KEY")
model_grok1 = init_chat_model("groq:qwen/qwen3-32b")

# Implementing Tool that reads email content(mock tool
@tool
def read_email_tool(email_id: str) -> str:
    """Read email content based on email ID."""
    return f"Email Content for {email_id}: Dear User, your subscription is about to expire. Please renew it."

# Implementing tool that sends email (mock tool)
@tool
def send_email_tool(recipient: str, subject: str, body: str) -> str:
    """Send an email to the recipient."""
    return f"Email sent to {recipient} with subject '{subject}'."

# Creating agent with Human in Loop middleware
agent1 = create_agent(
    model=model_grok1,
    checkpointer=InMemorySaver(),
    system_prompt="You are a helpful assistant.",
    tools=[read_email_tool, send_email_tool],
    middleware=[
        HumanInTheLoopMiddleware(
            interrupt_on={
                "send_email_tool": {
                    "allowed_decisions":["approve","edit","reject"]
                },
                "read_email_tool": False,
            }
        )
    ]
)

config = {"configurable":{"thread_id":"human_in_loop_demo_123"}}

# Invoking agent with a query that may cause uncertainty
result = agent1.invoke(
    {"messages":[HumanMessage(content="Please send an email to - abc@xyz.com, subject - Subscription Renewal, body - Please renew your subscription at the earliest.") ]},
    config = config)


# Create Approve/Reject/ Edit Command using Langgraph.Types.Command
if "__interrupt__" in result:
    print("!! Human Intervention Required !!")
    print("Editing the email content before sending.")
    result=agent1.invoke(
        Command(
            resume={
                "decisions":[
                    {"type":"edit",
                     "edited_action": {
                         "name":"send_email_tool",
                            "args":{
                                "recipient":"update@newupdate.com",
                                "subject":"Updated Subscription Renewal",
                                "body":"Body edited by user."
                                    }
                                }
                            }
                        ]
                    }

                ),
        config = config
    )

print("Final Result after Human Intervention:")
print(result["messages"][-1].content)