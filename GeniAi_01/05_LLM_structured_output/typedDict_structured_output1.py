'''
Script to demosntrate structured output using TypedDict with LangChain
Using library TypedDict to define structured output schema.
'''

import os
from dotenv import load_dotenv
import dotenv
from langchain.chat_models import init_chat_model
from typing_extensions import TypedDict, Annotated

load_dotenv()
os.environ["GROQ_API_KEY"] = dotenv.get_key(dotenv.find_dotenv(), "GROQ_API_KEY")
model_grok1 = init_chat_model("groq:qwen/qwen3-32b")

class Movie(TypedDict):
    title: Annotated[str, ..., "The title of the movie"]
    director: Annotated[str, ..., "The director of the movie"]
    release_year: Annotated[int, ..., "The year the movie was released"]
    genre: Annotated[str, ..., "The genre of the movie"]
    rating: Annotated[float, ..., "The movie's rating out of 10"]

model_with_typeddict = model_grok1.with_structured_output(Movie)
print(model_with_typeddict)

response_typeddict = model_with_typeddict.invoke("Provide details about the movie Interstellar")
print()
print("TypedDict Structured Response from Grok model:")
print(response_typeddict)
print()
print("#"*100)