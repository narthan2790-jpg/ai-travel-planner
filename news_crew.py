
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
search_tool = SerperDevTool(
    n_results=10
)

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
        f"Today's date is {date.today().isoformat()}. "
        "You are a technology news researcher. "
        "Use SerperDevTool to search the live web for "
        "the latest technology news. "
        "Search for articles published within the last "
        "30 days only. "
        "Prioritize news published in December 2026. "
        "Search topics including Artificial Intelligence, "
        "software, cybersecurity, gadgets and major "
        "technology companies. "
        "Verify the actual publication date from each "
        "original news source. "
        "Reject all articles published before "
        "the last 30 days. "
        "Never use historical news or outdated articles. "
        "Never invent headlines, dates or URLs. "
        "Return exactly three verified news stories, "
        "each with its headline, publication date, "
        "factual summary and direct source URL."
    ),
    expected_output=(
        "Exactly three verified technology news stories "
        "published within the last 30 days, each with "
        "a headline, publication date, summary "
        "and original source URL."
    ),
    agent=researcher
)



# TASK 2: WRITE NEWSLETTER
write = Task(
    description=(
        "Using only the three verified news stories supplied by the Researcher, "
        "write exactly three specific technology news stories. "
        "Each story must include its headline, publisher, verified publication date, "
        "brief factual summary and original source URL. "
        "Never invent dates, publishers, facts or URLs. "
        "Exclude any story whose source cannot be verified. "
        "Finish with one short overall explanation of why the stories matter."
    ),
    expected_output=(
        "Exactly 5 physical lines, with no extra blank lines:\n"
        "Line 1: Tech in 5 lines\n"
        "Line 2: 1. Headline | Publisher | Date | Summary | Source URL\n"
        "Line 3: 2. Headline | Publisher | Date | Summary | Source URL\n"
        "Line 4: 3. Headline | Publisher | Date | Summary | Source URL\n"
        "Line 5: Why it matters: Short overall takeaway."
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
