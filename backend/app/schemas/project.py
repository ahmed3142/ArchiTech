# /backend/app/schemas/project.py

from pydantic import BaseModel, Field
from typing import List, Optional, Union

# --- API Input Schema ---
class ProjectCreateRequest(BaseModel):
    idea_description: str = Field(..., example="An app that helps people find local dog walkers.")

# --- AI Output Schemas (for validation) ---

# THIS IS THE NEW, SIMPLIFIED GENERIC PERSONA
# This is all the Analyst agent needs to simulate the debate.
# Pydantic will automatically ignore any extra fields the AI adds
# (like 'dog_profile', 'age', 'occupation'), which is fine.
class Persona(BaseModel):
    """A single detailed user persona."""
    persona_name: str = Field(description="A creative, descriptive name for the persona (e.g., 'Security-Conscious Sam')")
    bio: str = Field(description="A short 1-2 sentence biography describing the persona and their core motivation.")
    goals: List[str] = Field(description="A list of 2-3 primary goals this persona has for the product.")
    frustrations: List[str] = Field(description="A list of 2-3 primary frustrations this persona has.")
    quote: Optional[str] = Field(None, description="A short, representative quote from the persona.")

class Personas(BaseModel):
    """A list of 3-5 conflicting user personas."""
    personas: List[Persona]

class UserStory(BaseModel):
    """A single, well-defined user story."""
    title: str = Field(description="A short, descriptive title for the user story.")
    description: str = Field(description="The full story in 'As a..., I want..., so that...' format.")
    acceptance_criteria: List[str] = Field(description="A list of 3-5 acceptance criteria.")
    
    # We keep these optional fields, as the PM agent finds them useful
    id: Optional[Union[str, int]] = Field(None, description="A unique story ID")
    story_id: Optional[str] = Field(None, description="A unique story ID, e.g., US001")
    priority: Optional[Union[str, int]] = Field(None, description="The priority, e.g., P0 or 1")
    persona: Optional[str] = Field(None, description="The persona this story relates to")
    epic: Optional[str] = Field(None, description="The epic this story belongs to")

# --- API Output Schema ---
class ProjectPlanResponse(BaseModel):
    """The final, developer-ready project plan."""
    user_stories: List[UserStory]