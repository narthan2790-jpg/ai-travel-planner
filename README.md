
# Week 4 Day 4 - Tech Newsletter Crew

## Project Overview
A two-agent AI technology newsletter built using Python, CrewAI, OpenAI API and Serper.

## Agents

### 1. Researcher
- Searches the web using SerperDevTool.
- Finds today's top three technology news stories.
- Provides headlines, summaries, dates and source URLs.

### 2. Writer
- Does not have any search tools.
- Uses the Researcher's output.
- Produces an exactly five-line technology newsletter.

## Workflow
1. Researcher searches for technology news.
2. Researcher provides findings to the Writer.
3. Writer creates the five-line newsletter.
4. Tasks execute sequentially using Process.sequential.

## Technologies
- Python
- CrewAI
- CrewAI Tools
- Serper API
- OpenAI API

## Installation

```bash
pip install -r requirements.txt
```

## API Configuration

Set these environment variables before running:

- OPENAI_API_KEY
- SERPER_API_KEY
- MODEL

Never upload API keys or .env files to GitHub.

## Run the Project

```bash
python news_crew.py
```

## Output
The final newsletter contains:
- One title
- Three technology news stories
- One concluding Why it matters line

## Assignment
Week 4 - Day 4
Build a Two-Agent Crew for a Tech Newsletter.
