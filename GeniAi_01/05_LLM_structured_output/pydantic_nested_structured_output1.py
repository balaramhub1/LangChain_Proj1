'''
Script to demonstrate nested structured output parsing with LangChain and Grok models.
Using Pydentic library to define nested structured output schema.
'''
import os
from dotenv import load_dotenv
import dotenv
from langchain.chat_models import init_chat_model
from pydantic import BaseModel, Field

load_dotenv()
os.environ["GROQ_API_KEY"] = dotenv.get_key(dotenv.find_dotenv(), "GROQ_API_KEY")
model_grok1 = init_chat_model("groq:qwen/qwen3-32b")

class Actor(BaseModel):
    name: str = Field(..., description="The name of the actor")
    role: str = Field(..., description="The role played by the actor in the movie")

class MovieDetails(BaseModel):
    title: str
    director: str
    release_year: int
    genre: str
    rating: float
    actors: list[Actor]
    genres: list[str]

model_with_nested_struct = model_grok1.with_structured_output(MovieDetails)

response_nested_structured = model_with_nested_struct.invoke("Provide detailed information about the movie The Dark Knight.")
print("Nested Structured Response from Grok model:")
print()
print(response_nested_structured)
print()
print("#"*100)
