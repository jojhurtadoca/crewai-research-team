import os
from dotenv import load_dotenv
from crewai import LLM

load_dotenv()

# Shared Hugging Face LLM
llm = LLM(
    model="huggingface/Qwen/Qwen2.5-7B-Instruct",
    api_key=os.environ.get("HUGGINGFACE_API_KEY"),
    temperature=0.7
)

# Groq LLM (Better for Manager/Routing)
groq_llm = LLM(
    model="groq/llama-3.3-70b-versatile",
    api_key=os.environ.get("GROQ_API_KEY"),
    temperature=0.4
)
