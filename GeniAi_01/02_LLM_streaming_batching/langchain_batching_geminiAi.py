'''
Script to demonstrate batching using google gemini AI model with langchain.
'''
from langchain_google_genai import ChatGoogleGenerativeAI
import os
from dotenv import load_dotenv

load_dotenv()
os.environ["GEMINI_API_KEY"] = os.getenv("GEMINI_API_KEY")
gemini_model = ChatGoogleGenerativeAI(model = "gemini-2.5-flash-lite")
print("Gemini Model : ", gemini_model)

batch_responses = gemini_model.batch(
    [
        "Write a poem about the sunrise.",
        "Explain the theory of relativity in simple terms.",
        "Describe the process of photosynthesis.",
        "What are the main causes of climate change?"
    ]
)

for response in batch_responses:
    print("Response: ", response.content)
    print("#"*50)

print("#"*50)
print("#"*50)
print("Responses by configuring concurrency i.e ")

batch_responses2 = gemini_model.batch(
    [
        "Write a poem about the sunrise.",
        "Explain the theory of relativity in simple terms.",
        "Describe the process of photosynthesis.",
        "What are the main causes of climate change?",
        "Whi is grass green?",
        "How do airplanes fly?",
        "What is quantum computing?",
        "Explain black holes."],
        config = {'max_concurrency': 3,}
)

for response in batch_responses2:
    print("Response: ", response.content)
    print("#"*50)