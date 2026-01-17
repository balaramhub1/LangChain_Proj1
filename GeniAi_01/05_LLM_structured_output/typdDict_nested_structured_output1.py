'''
Script to deomonstrate nested structured output using TypedDict with LangChain.
Using library TypedDict to define nested structured output schema.
'''

import os
from dotenv import load_dotenv
import dotenv
from langchain.chat_models import init_chat_model
from typing_extensions import TypedDict, Annotated

load_dotenv()
os.environ["GROQ_API_KEY"] = dotenv.get_key(dotenv.find_dotenv(), "GROQ_API_KEY")
model_grok1 = init_chat_model("groq:qwen/qwen3-32b")

class Actor(TypedDict):
    name: Annotated[str, ..., "The name of the actor"]
    role: Annotated[str, ..., "The role played by the actor in the movie"]

class MovieDetails(TypedDict):
    title: Annotated[str,"The title of the movie"]
    director: Annotated[str,"The director of the movie"]
    release_year: Annotated[int, "The year the movie was released"]
    rating: Annotated[float,"The movie's rating out of 10"]
    actors: Annotated[list[Actor], "List of main actors in the movie"]
    genres: Annotated[list[str], "List of genres applicable to the movie"]

model_with_nested_typeddict = model_grok1.with_structured_output(MovieDetails)

response_nested_typeddict = model_with_nested_typeddict.invoke("Provide detailed information about the movie Interstellar.")
print("Nested TypedDict Structured Response from Grok model:")
print()
print(response_nested_typeddict)
print()
print("#"*100)
print(model_grok1.profile)
print()