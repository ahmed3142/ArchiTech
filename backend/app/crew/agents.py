import os
from crewai import Agent
# Schemas are no longer needed here since we are not using output_pydantic

# --- THIS IS THE SIMPLIFIED LLM DEFINITION ---
# We just define the model string for LiteLLM.
# LiteLLM (used by CrewAI) will automatically find the
# GOOGLE_API_KEY from your .env file.
google_llm = "gemini/gemini-2.5-pro"


# Agent 1: The Persona Generator
persona_agent = Agent(
    role="User Persona Architect",
    goal="Generate 4 distinct, conflicting user personas for a new product idea.",
    backstory="You are an expert market researcher. Your job is to instantly create a realistic 'focus group' of conflicting personalities.",
    llm=google_llm,
    verbose=True,
    allow_delegation=False,
)

# Agent 2: The Analyst (Debate Moderator)
analyst_agent = Agent(
    role="AI Debate Moderator & Analyst",
    goal="Take a list of user personas, *imagine* the debate they would have, and identify the top 3-5 key features, conflicts, and resolutions.",
    backstory="You are a master facilitator. You observe conflicting needs and synthesize their 'imagined' debate into a concise summary.",
    llm=google_llm,
    verbose=True,
    allow_delegation=False
)

# Agent 3: The PM (The Architect)
pm_agent = Agent(
    role="Senior Product Manager",
    goal="Take the analyst's debate summary and turn it into a prioritized list of user stories, formatted as a complete project plan.",
    backstory="You are a 10-year veteran PM. You take high-level conflicts and turn them into actionable, crystal-clear user stories.",
    llm=google_llm,
    verbose=True,
    allow_delegation=False,
)