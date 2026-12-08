
import os
from crewai import Agent, Task, Crew

# Check API key
if not os.getenv("OPENAI_API_KEY"):
    raise ValueError("OPENAI_API_KEY is not configured.")

# Select AI model
model = os.getenv("MODEL", "openai/gpt-4o-mini")

# Get city from user
city = input("Which city would you like to explore? ")

# Create Travel Planner Agent
planner = Agent(
    role="Experienced Travel Planner",
    goal=(
        "Recommend exactly three interesting places "
        "to visit in the requested city."
    ),
    backstory=(
        "You are an experienced travel advisor who helps "
        "tourists and families discover attractions. You provide "
        "accurate descriptions and practical visiting tips."
    ),
    llm=model,
    verbose=True
)

# Create Task
task = Task(
    description=(
        "Suggest exactly 3 places to visit in {city}. "
        "For each place, provide its name, a short description "
        "and the best time to visit. Do not suggest more or fewer "
        "than 3 places."
    ),
    expected_output=(
        "Exactly 3 numbered recommendations. Each must include "
        "the attraction name, short description and best time "
        "to visit. Keep the answer concise."
    ),
    agent=planner
)

# Create Crew
crew = Crew(
    agents=[planner],
    tasks=[task],
    verbose=True
)

# Run Crew
result = crew.kickoff(inputs={"city": city})

# Print result
print("\n===== YOUR TRAVEL PLAN =====\n")
print(result)

# Save result to a text file
with open("travel_plan_output.txt", "w", encoding="utf-8") as file:
    file.write(str(result))

print("\nTravel plan saved successfully!")
