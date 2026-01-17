'''
Script to demonstrate comparision of structured output parsing by pydantic, typeddict and dataclasses with LangChain.
Using Pydentic, TypedDict and Dataclasses libraries to define structured output schema.
'''
import os
from dotenv import load_dotenv
import dotenv
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from pydantic import BaseModel, Field
from typing_extensions import TypedDict, Annotated
from dataclasses import dataclass

load_dotenv()
os.environ["GROQ_API_KEY"] = dotenv.get_key(dotenv.find_dotenv(), "GROQ_API_KEY")
model_grok1 = init_chat_model("groq:qwen/qwen3-32b")

user_input = """Ramesh is a software engineer at TechCorp. His email is ramesh@mahesh.com, his phone number is 9887876568.
and his full name is Ramesh Kumar Changati."""

# Pydantic Structured Output
class ContactInfoModel(BaseModel):
    name: str = Field(..., description="The full name of the contact")
    email: str = Field(..., description="The email address of the contact")
    phone: str = Field(..., description="The phone number of the contact")

# TypedDict Structured Output
class ContactInfoTypedDict(TypedDict):
    name: Annotated[str, "The full name of the contact"]
    email: Annotated[str, "The email address of the contact"]
    phone: Annotated[str, "The phone number of the contact"]

# Dataclass Structured Output
@dataclass
class ContactInfoDataclass:
    name: str  # The full name of the contact
    email: str  # The email address of the contact
    phone: str  # The phone number of the contact

# Creating agent with Pydantic Structured Output
pydantic_agent = create_agent(
    model=model_grok1,
    response_format=ContactInfoModel
)

# Creating agent with TypedDict Structured Output
typeddict_agent = create_agent(
    model=model_grok1,
    response_format=ContactInfoTypedDict
)

# Creating agent with Dataclass Structured Output
dataclass_agent = create_agent(
    model=model_grok1,
    response_format=ContactInfoDataclass
)

# Using invoke method to get response from Pydantic Structured Output agent
response_pydantic = pydantic_agent.invoke(
    {
        "messages": [
            {"role": "user",
             "content": user_input}
        ]
    }
)

print("Response with Pydantic Structured Output:")
print(response_pydantic["messages"][-1].content)
print("#" * 50)
print("Total response is : ", response_pydantic)
print("#" * 50)
print("Pydantic structured Response : ",response_pydantic["structured_response"])
print()
print()

# Using invoke method to get response from TypedDict Structured Output agent
response_typeddict = typeddict_agent.invoke(
    {
        "messages": [
            {"role": "user",
             "content": user_input}
        ]
    }
)

print("Response with TypedDict Structured Output:")
print(response_typeddict["messages"][-1].content)
print("#" * 50)
print("Total response is : ", response_typeddict)
print("#" * 50)
print("TypedDict structured Response : ",response_typeddict["structured_response"])
print()
print()

# Using invoke method to get response from Dataclass Structured Output agent
response_dataclass = dataclass_agent.invoke(
    {
        "messages": [
            {"role": "user",
            "content": user_input}
        ]
    }
)
print("Response with Dataclass Structured Output:")
print(response_dataclass["messages"][-1].content)
print("#" * 50)
print("Total response is : ", response_dataclass)
print("#" * 50)
print("Dataclass structured Response : ",response_dataclass["structured_response"])

