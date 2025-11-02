// This interface defines the structure of a single User Story
export interface UserStory {
  title: string;
  description: string;
  acceptance_criteria: string[];
  // We add these optional fields to match the schema we updated
  id?: string | number;
  story_id?: string;
  priority?: string | number;
  persona?: string;
  epic?: string;
}

// This interface defines the main API response
export interface ProjectPlanResponse {
  user_stories: UserStory[];
}