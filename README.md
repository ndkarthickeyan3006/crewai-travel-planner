# CrewAI Travel Planner Agent

## Project Description
This project is part of the Week 4 - Day 3 assignment.

It uses CrewAI to create an AI-powered Travel Planner Agent that recommends exactly three places to visit in a city entered by the user.

## Technologies Used
- Python 3.12
- CrewAI
- OpenAI API
- Visual Studio Code

## Features
- Accepts a city name from the user.
- Creates one Travel Planner Agent.
- Assigns one Task to the agent.
- Creates a Crew.
- Generates exactly three travel recommendations.
- Displays the agent's execution using verbose mode.

## How to Run

1. Install Python 3.12.
2. Install CrewAI:

```bash
pip install crewai
```

3. Configure your OpenAI API key:

```powershell
$env:OPENAI_API_KEY="YOUR_API_KEY"
$env:MODEL="openai/gpt-4o-mini"
```

4. Run:

```bash
python travel_planner.py
```

## Example
Input: Jaipur

Output:
1. Hawa Mahal
2. Amber Fort
3. City Palace

## Author
Student Project - CrewAI Travel Planner
