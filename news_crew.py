
import os
from datetime import date
from crewai import Agent, Task, Crew, Process
from crewai_tools import SerperDevTool

# Check API keys
if not os.getenv("OPENAI_API_KEY"):
    raise ValueError("OPENAI_API_KEY is missing")

if not os.getenv("SERPER_API_KEY"):
    raise ValueError("SERPER_API_KEY is missing")

# Model configuration
model = os.getenv("MODEL", "openai/gpt-4o-mini")

# Search tool - Researcher only
search_tool = SerperDevTool()

# AGENT 1: RESEARCHER
researcher = Agent(
    role="Technology News Researcher",
    goal="Find today's top three verified technology news stories.",
    backstory=(
        "You are an experienced technology journalist. "
        "You research AI, software, cybersecurity, gadgets, "
        "startups and global technology developments. "
        "You verify publication dates and source links."
    ),
    tools=[search_tool],
    verbose=True,
    llm=model
)

# AGENT 2: WRITER (NO SEARCH TOOLS)
writer = Agent(
    role="Technology Newsletter Writer",
    goal="Convert research findings into a concise five-line newsletter.",
    backstory=(
        "You are a professional technology newsletter editor. "
        "You write simple, accurate and engaging news summaries. "
        "You only use the research supplied to you."
    ),
    verbose=True,
    llm=model
)

# TASK 1: RESEARCH
find = Task(
    
    description=(
        "Use ONLY the research provided by the Researcher. "
        "Create a professional technology newsletter in exactly five lines. "
        "Line 1: A catchy newsletter title. "
        "Lines 2, 3 and 4: Three numbered technology news stories. "
        "Each story MUST include its headline, publication date, "
        "short factual summary and direct source URL. "
        "Line 5: One concluding sentence explaining why the news matters. "
        "Preserve the original source URLs and dates exactly. "
        "Do not invent news, dates or URLs. "
        "If any source information is missing, clearly state that it is unavailable. "
        "Do not add blank lines or additional headings."
    ),
    expected_output=(
        "Exactly five lines: one newsletter title, "
        "three numbered technology news stories containing headlines, "
        "publication dates, summaries and source URLs, "
        "and one concluding Why it matters sentence. "
        "No extra lines."
    ),

    agent=researcher
)

# TASK 2: WRITE NEWSLETTER

write = Task(
    description=(
        "Use ONLY the research provided by the Researcher. "
        "Write a technology newsletter in exactly five lines. "
        "Line 1: A catchy newsletter title. "
        "Lines 2, 3 and 4: Three numbered technology news stories. "
        "Each story must include its headline, publication date, "
        "short factual summary and direct source URL. "
        "Preserve source URLs and dates exactly as provided. "
        "Never invent news, dates or URLs. "
        "If information is missing, state that it is unavailable. "
        "Line 5: One concluding Why it matters sentence. "
        "Do not add blank lines or extra headings."
    ),
    expected_output=(
        "Exactly five lines: one title, three numbered technology "
        "news stories with headlines, dates, summaries and source URLs, "
        "and one concluding Why it matters sentence."
    ),
    agent=writer,
    context=[find]
)


# CREATE TWO-AGENT CREW
crew = Crew(
    agents=[researcher, writer],
    tasks=[find, write],
    process=Process.sequential,
    verbose=True
)

# EXECUTE CREW
result = crew.kickoff()

newsletter = result.raw if hasattr(result, "raw") else str(result)

print("\n===== FINAL TECHNOLOGY NEWSLETTER =====\n")
print(newsletter)

# SAVE OUTPUT
with open("tech_newsletter_output.txt", "w", encoding="utf-8") as file:
    file.write(newsletter)

print("\nNewsletter saved successfully!")
