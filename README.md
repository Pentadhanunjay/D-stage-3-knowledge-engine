# D-AI Stage 3 – Knowledge Engine

This stage implements an internet-backed knowledge engine for the D-AI personal assistant.

## Features
- Real-time web search using Bing
- English-only information filtering
- Content extraction using BeautifulSoup
- Safe, non-hallucinating summarization
- Persistent in-memory knowledge storage
- Modular, API-ready architecture

## File Structure
D-stage-3-knowledge-engine/
│
├── app.py # Main entry point
├── search_engine.py # Web search and content extraction
├── summarizer.py # Rule-based knowledge summarization
├── memory.py # Knowledge storage
├── config.py # Configuration (future use)
├── requirements.txt
└── README.md


## How It Works
1. User asks a question
2. The system searches the internet
3. Relevant English content is extracted
4. A safe summarizer generates a factual answer
5. Knowledge is stored in memory for future use

## Example
Ask me anything: what is python used for?


Output:
Python is a general-purpose programming language widely used for automation,
web development, data science, artificial intelligence, and building tools
across many industries.


## Status
✔ Stage-3 completed  
➡ Next: Stage-4 (LLM integration / Voice / Memory recall)

