
import os
from crewai import Agent, Task, Crew, Process
from crewai_tools import SerperDevTool

# Check API keys
if not os.getenv("OPENAI_API_KEY"):
    raise ValueError("OPENAI_API_KEY is missing")

if not os.getenv("SERPER_API_KEY"):
    raise ValueError("SERPER_API_KEY is missing")

# Initialize Google search tool
search_tool = SerperDevTool()

# Get city from user
city = input("Enter city for travel news: ")

# Create AI Agent
researcher = Agent(
    role="Travel News Researcher",
    goal=f"Find the latest travel news and updates about {city}",
    backstory=(
        "You are an experienced travel researcher. "
        "You find useful travel updates, attractions, "
        "events and tourism information."
    ),
    tools=[search_tool],
    verbose=True,
    llm=os.getenv("MODEL", "openai/gpt-4o-mini")
)

# Create Task
task = Task(
    
description=(
    f"Find the latest verified travel news about {city}. "
    "Only include news published between November 8, 2026 "
    "and December 8, 2026. "
    "Use Google search date filters where possible. "
    "Verify the actual publication date of every result. "
    "Do not use articles from 2023, 2024 or 2025. "
    "Do not invent publication dates or news. "
    "Prefer reliable news websites and official tourism sources. "
    "Include headlines, descriptions, publication dates "
    "and direct source links. "
    "If fewer than five recent updates exist, return fewer."
),

    
expected_output=(
    "A verified report containing up to five travel news "
    "updates published between November 8 and December 8, 2026. "
    "Each update must include its actual publication date, "
    "headline, description and direct source URL. "
    "Exclude outdated or unverified information."
),

    agent=researcher
)

# Create Crew
crew = Crew(
    agents=[researcher],
    tasks=[task],
    process=Process.sequential,
    verbose=True
)

# Execute
result = crew.kickoff()

print("\n===== TRAVEL NEWS REPORT =====\n")
print(result)

# Save report
with open("travel_news_output.txt", "w", encoding="utf-8") as file:
    file.write(str(result))

print("\nReport saved successfully!")
