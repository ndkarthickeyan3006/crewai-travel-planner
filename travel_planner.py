
import os

from crewai import Agent, Task, Crew, LLM


# Step 1: Configure the language model
model_name = os.getenv("MODEL", "openai/gpt-4o-mini")

if not os.getenv("OPENAI_API_KEY"):
    raise ValueError("Please set your OPENAI_API_KEY environment variable.")

llm = LLM(model=model_name)


# Step 2: Ask the user for a city
city = input("Which city would you like to explore? ").strip()

if not city:
    raise ValueError("City name cannot be empty.")


# Step 3: Create the Travel Planner Agent
planner = Agent(
    role="You are an experienced travel planner.",

    goal=(
        "Your goal is to recommend exactly three interesting "
        "places to visit in the city provided by the user."
    ),

    backstory=(
        "You are a knowledgeable travel planner who helps tourists "
        "discover famous attractions, cultural landmarks, and memorable "
        "experiences. You write clear and useful recommendations "
        "for first-time visitors."
    ),

    verbose=True,
    llm=llm
)


# Step 4: Create the Task
task = Task(
    description="""
    Suggest exactly 3 places to visit in {city}.

    For each place, provide:
    1. Name of the place.
    2. A short description.
    3. Why visitors should visit it.

    Do not provide more or fewer than 3 places.
    """,

    expected_output="""
    Exactly 3 numbered recommendations.

    Each recommendation must include:
    - Place name
    - Short description
    - Reason to visit

    Keep the response concise and easy to read.
    """,

    agent=planner
)


# Step 5: Create the Crew
crew = Crew(
    agents=[planner],
    tasks=[task]
)


# Step 6: Execute the Crew
result = crew.kickoff(inputs={"city": city})


# Step 7: Print the result
print("\n===== TRAVEL PLANNER RESULTS =====")
print(result)
