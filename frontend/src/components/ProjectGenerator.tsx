// This line is essential. It tells Next.js that this is an
// interactive component that runs in the browser, not on the server.
"use client";

import { useState } from "react";
import { ProjectPlanResponse, UserStory } from "@/types/project";

export default function ProjectGenerator() {
  // --- State Hooks ---
  // 1. To store the user's idea text
  const [idea, setIdea] = useState("An app that helps people find local dog walkers.");
  // 2. To store the final plan we get back from the API
  const [plan, setPlan] = useState<ProjectPlanResponse | null>(null);
  // 3. To show a loading spinner
  const [isLoading, setIsLoading] = useState(false);
  // 4. To show any errors
  const [error, setError] = useState<string | null>(null);

  
  // --- API Call Function ---
  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault(); // Stop the form from refreshing the page
    
    // Reset the state for a new request
    setIsLoading(true);
    setPlan(null);
    setError(null);

    try {
      // Call our FastAPI backend
      const response = await fetch(
        "http://localhost:8000/api/v1/project/", // This is our backend URL
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            idea_description: idea,
          }),
        }
      );

      // Handle bad responses (e.g., 500 errors)
      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || "Something went wrong on the server.");
      }

      // We got a good response (201 Created)
      const data: ProjectPlanResponse = await response.json();
      setPlan(data);

    } catch (err: any) {
      setError(err.message);
    } finally {
      setIsLoading(false);
    }
  };

  // --- Render the Component (JSX) ---
  return (
    <div className="w-full max-w-4xl">
      {/* --- 1. The Form --- */}
      <form onSubmit={handleSubmit} className="mb-8">
        <label htmlFor="idea" className="block text-lg font-medium text-gray-300">
          Enter your product idea:
        </label>
        <textarea
          id="idea"
          value={idea}
          onChange={(e) => setIdea(e.target.value)}
          className="mt-2 w-full h-24 p-3 border border-gray-600 rounded-md bg-gray-800 text-white focus:ring-2 focus:ring-blue-500"
          placeholder="e.g., A social media app for book lovers..."
        />
        <button
          type="submit"
          disabled={isLoading}
          className="mt-4 px-6 py-3 bg-blue-600 text-white font-semibold rounded-md hover:bg-blue-700 disabled:bg-gray-500 disabled:cursor-not-allowed"
        >
          {isLoading ? "Generating..." : "Generate Project Plan"}
        </button>
      </form>

      {/* --- 2. The Results Area --- */}
      <div className="mt-10">
        {/* Loading State */}
        {isLoading && (
          <div className="text-center">
            <p className="text-lg text-white">🚀 Launching AI Agora...</p>
            <p className="text-gray-400">Personas are debating... this may take a minute.</p>
          </div>
        )}

        {/* Error State */}
        {error && (
          <div className="p-4 bg-red-900 border border-red-700 text-white rounded-md">
            <strong>Error:</strong> {error}
          </div>
        )}

        {/* Success State */}
        {plan && (
          <div className="space-y-6">
            <h2 className="text-3xl font-bold text-white">Your Generated Plan</h2>
            {plan.user_stories.map((story, index) => (
              <div key={index} className="bg-gray-800 border border-gray-700 rounded-lg p-6 shadow-lg">
                <h3 className="text-xl font-semibold text-blue-400 mb-2">{story.title}</h3>
                <p className="text-gray-300 italic mb-4">{story.description}</p>
                <h4 className="font-semibold text-gray-400 mb-2">Acceptance Criteria:</h4>
                <ul className="list-disc list-inside pl-4 text-gray-400 space-y-1">
                  {story.acceptance_criteria.map((criteria, i) => (
                    <li key={i}>{criteria}</li>
                  ))}
                </ul>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}