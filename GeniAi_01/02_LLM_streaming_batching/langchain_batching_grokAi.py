'''
Script to demonstrate batching using langchain with Grok AI model.
'''
import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_groq import ChatGroq

load_dotenv()
os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

model_grok1 = ChatGroq(model = "qwen/qwen3-32b")
batch_responses = model_grok1.batch(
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


batch_responses2 = model_grok1.batch(
    [
        "Write a poem about the sunrise.",
        "Explain the theory of relativity in simple terms.",
        "Describe the process of photosynthesis.",
        "What are the main causes of climate change?",
        "Whi is grass green?",
        "How do airplanes fly?",
        "What is quantum computing?",
        "Explain black holes."],
        config = {'max_concurrency': 3, 'batch_size': 2}
)

for response in batch_responses2:
    print("Response: ", response.content)
    print("#"*50)