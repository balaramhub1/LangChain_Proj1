'''
Script to demonstrate Message output alongside parsed structured output with LangChain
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

# To see the message output alongside the parsed structure we set the "include_raw" parameter to True

class Movie(BaseModel):
    title: str = Field(..., description="The title of the movie")
    director: str = Field(..., description="The director of the movie")
    release_year: int = Field(..., description="The year the movie was released")
    genre: str = Field(..., description="The genre of the movie")
    rating: float = Field(..., description="The movie's rating out of 10")

response = model_grok1.invoke("Provide details about the movie The Matrix.")
print()
print("Unstructured Response from Grok model:")
print(response)
print()
print("#"*100)
print()

model_with_struct = model_grok1.with_structured_output(Movie, include_raw=True)
print(model_with_struct)
print("#"*100)
print()
response_structured = model_with_struct.invoke("Provide details about the movie The Matrix.")
print("Structured Response with Raw Message from Grok model:")
print(response_structured)
print()