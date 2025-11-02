# /backend/app/api/v1/endpoints/project.py
from fastapi import APIRouter, HTTPException
from app.schemas.project import ProjectCreateRequest, ProjectPlanResponse
from app.crew.main_crew import run_architech_crew

router = APIRouter()

@router.post(
    "/", 
    response_model=ProjectPlanResponse, 
    status_code=201
)
async def create_project_plan(
    request: ProjectCreateRequest
):
    """
    Accepts a new product idea and generates a full developer backlog.
    """
    try:
        print(f"🚀 Received idea: {request.idea_description}")

        # This is where we run our AI logic
        # For a real app, use `asyncio.to_thread` or FastAPI's `BackgroundTask`
        plan = run_architech_crew(request.idea_description)

        if not plan:
            raise HTTPException(status_code=500, detail="AI crew failed to generate a plan.")

        print("✅ Plan generated successfully.")
        return plan

    except Exception as e:
        print(f"Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))