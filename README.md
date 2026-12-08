# AI Travel Planner & Travel News Research Agent

## Project Overview
This project demonstrates AI-powered travel planning and travel news research using Python, CrewAI and OpenAI.

## Project 1: AI Travel Planner
- Accepts a city name from the user.
- Uses a CrewAI agent to recommend exactly three tourist attractions.
- Provides descriptions and the best time to visit.
- Displays the travel plan in the terminal.
- Saves the travel plan into a text file.

## Project 2: AI Travel News Research Agent
- Accepts a city name from the user.
- Uses CrewAI agents and web search tools.
- Researches recent travel news published within the last 30 days.
- Collects headlines, descriptions, publication dates and source links.
- Saves the research report into a text file.

## Technologies Used
- Python
- CrewAI
- CrewAI Tools
- OpenAI API
- Serper API
- Visual Studio Code
- Git and GitHub

## Project Files
- `travel_planner.py` – AI Travel Planner source code.
- `news_crew.py` – Travel News Research Agent source code.
- `requirements.txt` – Python dependencies.
- `travel_plan_output.txt` – Generated travel plan.
- `travel_news_output.txt` – Generated travel news report.
- `execution_screenshot.png` – Project execution screenshot.
- `README.md` – Project documentation.
- `.gitignore` – Files excluded from Git tracking.

## Installation and Execution

### 1. Clone the repository
```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd ai-travel-planner
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure API keys
Set your OPENAI_API_KEY and SERPER_API_KEY environment variables before running the applications.

### 4. Run AI Travel Planner
```bash
python travel_planner.py
```

### 5. Run Travel News Agent
```bash
python news_crew.py
```

## Security
Never upload API keys, passwords or `.env` files to GitHub.

## Author
AI Travel Planner Assignment
