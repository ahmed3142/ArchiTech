from crewai import Task
from app.crew.agents import persona_agent, analyst_agent, pm_agent
# We don't need to import the schemas here anymore

# Task 1: Create the "Focus Group"
task_1_personas = Task(
    description=(
        "Generate 4 conflicting user personas for this product idea: '{idea_description}'"
    ),
    expected_output=(
        "A JSON object as a raw string. The JSON object must have a single key "
        "'personas', which is a list of 4 persona objects. "
        "Each persona object must have 'persona_name', 'bio', 'goals', and 'frustrations'. "
        "Example: {'personas': [{'persona_name': '...', 'bio': '...', 'goals': [], 'frustrations': []}]}"
    ),
    agent=persona_agent
)

# Task 2: Moderate the "Debate"
task_2_analysis = Task(
    description=(
        "Analyze the conflicting personas provided and simulate the debate they would have. "
        "Summarize the key features, arguments, and trade-offs that emerge."
    ),
    expected_output="A concise summary of the 'debate,' highlighting the main features and conflicts.",
    agent=analyst_agent,
    context=[task_1_personas] 
)

# Task 3: Write the "Blueprint"
task_3_plan = Task(
    description=(
        "Take the debate summary and create a full project plan. The plan must include "
        "user stories with titles, descriptions, and acceptance criteria."
    ),
    expected_output=(
        "A JSON object as a raw string. The JSON object MUST have a single root key: "
        "'user_stories', which is a list of story objects. "
        "Each story object must have 'title', 'description', and 'acceptance_criteria'. "
        "Example: {'user_stories': [{'title': '...', 'description': '...', 'acceptance_criteria': []}]}"
    ),
    agent=pm_agent,
    context=[task_2_analysis]
)