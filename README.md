# LinkedIn Content Creator
## Multi-Agent Pipeline · LangGraph + Gemini
A multi-agent system that researches a topic on the web, picks the angle that best fits your brand, writes a LinkedIn post in your voice, and has a critic score it, rewriting until it passes.
## Agent Pipeline
```
START
  │
  ▼
[Researcher]  →  Searches Tavily + Exa, scrapes URLs, extracts 5 insights, generates 5 topics
  │
  ▼
[Aligner]     →  Picks the 1 best topic for the brand
  │
  ▼
[Writer]      →  Drafts post in brand voice
  │
  ▼
[Critic]      →  Scores post (1-10 across 5 dimensions)
  │
  ├── APPROVED (score ≥ 7.5)  →  END
  │
  └── REWRITE  (up to 3x)     →  back to [Writer]
```
Project Structure
```
├── .env.example          # Template for your API keys
├── config.py             # Model names and API key loading
├── state.py              # LangGraph TypedDict state schema
├── pipeline.py           # Graph definition and routing logic
├── main.py               # Entry point
├── prompts.py            # All system prompts + brand context
├── gemini_client.py      # Gemini API wrapper with retry
├── json_parser.py        # Robust JSON extractor for LLM output
├── tools.py              # Tavily, Exa, Firecrawl search/scrape tools
├── requirements.txt
├── agents/
│   ├── researcher.py     # Searches web, extracts insights, generates topics
│   ├── aligner.py        # Picks the best topic for the brand
│   ├── writer.py         # Drafts post in brand voice
│   └── critic.py         # Scores post and approves or requests rewrite
└── utils/
    └── logger.py         # Structured logging to console + file
```
Setup
1. Install dependencies
```bash
pip install -r requirements.txt
```
2. Add your API keys
Copy `.env.example` to `.env` in the project root and fill in your keys:
```
GEMINI_API_KEY=your_gemini_key
TAVILY_API_KEY=your_tavily_key
EXA_API_KEY=your_exa_key
FIRECRAWL_API_KEY=your_firecrawl_key
NEWS_API_KEY=your_newsapi_key
```
## Get your keys here:
### Gemini: https://aistudio.google.com/apikey
### Tavily: https://tavily.com
### Exa: https://exa.ai
### Firecrawl: https://firecrawl.dev
### NewsAPI: https://newsapi.org
3. Run the pipeline
```bash
python main.py
```
## How It Works
Set a broad theme in `main.py` (e.g. `"Agentic AI"`, `"LangGraph"`, `"RAG systems"`).
The pipeline runs the four agents in sequence, looping Writer and Critic until the post is approved.
The final approved post is printed to the console.
All agent activity is logged to `logs/pipeline.log`.
Reliability Features
Retry and fallback: Gemini calls retry with backoff and fall back to other models when one is overloaded.
Scraper fallback: if Firecrawl fails or times out, a fallback scraper takes over.
Robust JSON parsing: `json_parser.py` extracts structured output even when the model adds extra text.
Customizing the Brand Voice
Edit `prompts.py` and update `BRAND_CONTEXT` with your own post examples and voice rules.
Models
Model names live in `config.py` and can change as Google retires preview models. List the models your key can use with:
```bash
python -c "from config import GEMINI_API_KEY; from google import genai; c=genai.Client(api_key=GEMINI_API_KEY); [print(m.name) for m in c.models.list()]"
```
