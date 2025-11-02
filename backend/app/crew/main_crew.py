import json
from json.decoder import JSONDecodeError
from crewai import Crew, Process
from app.crew.agents import persona_agent, analyst_agent, pm_agent
from app.crew.tasks import task_1_personas, task_2_analysis, task_3_plan
from app.schemas.project import ProjectPlanResponse

def run_architech_crew(idea: str) -> ProjectPlanResponse:
    """
    Runs the ArchiTECH crew based on a product idea.
    """
    architech_crew = Crew(
        agents=[persona_agent, analyst_agent, pm_agent],
        tasks=[task_1_personas, task_2_analysis, task_3_plan],
        process=Process.sequential,
        verbose=True
    )
    
    inputs = {"idea_description": idea}
    result = architech_crew.kickoff(inputs)

    # --- THIS IS THE ROBUST FIX ---
    if not result or not result.tasks_output:
         print("Error: The crew ran but produced no task outputs.")
         return None

    # 1. Get the raw string output from the very last task
    # The correct attribute is .raw
    last_task_output = result.tasks_output[-1]
    raw_json_string = last_task_output.raw
    
    if not raw_json_string:
        print("Error: The last task returned an empty output.")
        return None
        
    print(f"Raw output from final agent: {raw_json_string}")

    try:
        # 2. Find the JSON blob in the raw string
        # LLMs sometimes add ```json ... ``` tags
        json_start = raw_json_string.find('{')
        json_end = raw_json_string.rfind('}') + 1
        
        if json_start == -1 or json_end == -1:
            raise JSONDecodeError("Could not find JSON in the raw output.", raw_json_string, 0)
            
        clean_json_string = raw_json_string[json_start:json_end]
        
        # 3. Parse the string into a Python dictionary
        data_dict = json.loads(clean_json_string)
        
        # 4. Validate the dictionary against our Pydantic model
        validated_output = ProjectPlanResponse.model_validate(data_dict)
        
        print("✅ Pydantic validation successful. Returning plan.")
        return validated_output # This is the happy path!

    except JSONDecodeError as e:
        print(f"Error: Failed to decode JSON from the agent's output. {e}")
        print(f"Raw output that failed parsing: {raw_json_string}")
        return None
    except Exception as e:
        print(f"Error: Failed to validate the parsed JSON. {e}")
        parsed_data = locals().get('data_dict', 'No data was parsed.')
        print(f"Parsed dictionary that failed validation: {parsed_data}")
        return None
    # --- END OF FIX ---