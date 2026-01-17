'''
Script to demonstrate structured output parsing with LangChain and Ollama models.
Using Pydentic library to define structured output schema.
'''

import os
from dotenv import load_dotenv
import dotenv
from langchain.chat_models import init_chat_model

from pydantic import BaseModel, Field

load_dotenv()
os.environ["GROQ_API_KEY"] = dotenv.get_key(dotenv.find_dotenv(), "GROQ_API_KEY")
model_grok1 = init_chat_model("groq:qwen/qwen3-32b")

class Movie(BaseModel):
    title: str = Field(..., description="The title of the movie")
    director: str = Field(..., description="The director of the movie")
    release_year: int = Field(..., description="The year the movie was released")
    genre: str = Field(..., description="The genre of the movie")
    rating: float = Field(..., description="The movie's rating out of 10")

model_with_struct = model_grok1.with_structured_output(Movie)
print(model_with_struct)

response = model_grok1.invoke("Provide details about the movie Inception.")
print()
print("Unstructured Response from Grok model:")
print(response)
print()
print("#"*100)
print()
response_structured = model_with_struct.invoke("Provide details about the movie Inception.")
print("Structured Response from Grok model:")
print(response_structured)
