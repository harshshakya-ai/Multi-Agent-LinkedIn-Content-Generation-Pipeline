import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
EXA_API_KEY = os.getenv("EXA_API_KEY")
FIRECRAWL_API_KEY = os.getenv("FIRECRAWL_API_KEY")
NEWS_API_KEY = os.getenv("NEWS_API_KEY")


MODELS = {
    "researcher": "gemini-3.8-flash",
    "aligner": "gemini-3.8-flash",
    "writer": "gemini-3.8-flash",
    "critic": "gemini-3.5-flash-lite"
}