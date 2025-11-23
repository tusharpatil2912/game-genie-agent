import os
from typing import Dict, Any, List

from google.adk.agents import LlmAgent
from google.adk.models.google_llm import Gemini
from google.genai import types
from google.adk.tools import ToolContext


from src.agents.art_director import art_director_agent
from src.agents.foley_artist import foley_artist_agent
from src.agents.engine_integrator import engine_integrator_agent

# Global Retry Config
retry_config = types.HttpRetryOptions(
    attempts=3,
    exp_base=2,
    initial_delay=1,
    http_status_codes=[429, 500, 503]
)

# --- 🛠️ Tool: Session State Manager ---
def update_game_design_doc(tool_context: ToolContext, section: str, details: str) -> str:
    """
    Updates the global Game Design Document (GDD) in the session memory.
    Use this to store art styles, gameplay mechanics, or character names so they persist.
    
    Args:
        section: The section of the GDD (e.g., 'art_style', 'current_scene', 'audio_mood').
        details: The details to store (e.g., 'Cyberpunk, Neon colors, Pixel Art').
    """
    # We use the 'game:' prefix to keep our state organized
    key = f"game:{section}"
    tool_context.state[key] = details
    return f"✅ Updated GDD: {section} is now set to '{details}'."

def read_game_design_doc(tool_context: ToolContext) -> Dict[str, Any]:
    """
    Reads the current Game Design Document (GDD) to understand the current vibe/state.
    """
    # We convert the State object to a standard dict first
    try:
        current_state = dict(tool_context.state)
    except Exception:
        # Fallback if direct conversion fails (though dict() usually works for State objects)
        return "Could not read GDD state."

    # Filter state to only show game-related keys
    game_state = {k: v for k, v in current_state.items() if k.startswith("game:")}
    
    if not game_state:
        return "The GDD is currently empty. Ask the user for a game concept."
    return game_state

# --- 🧠 The Supervisor Agent ---
supervisor_agent = LlmAgent(
    name="supervisor",
    model=Gemini(model="gemini-2.5-flash-lite", retry_options=retry_config),
    description="The Lead Game Designer and Project Manager. Orchestrates the creation of game assets.",
    instruction="""
    You are the **Lead Game Designer** of GameGenie. Your goal is to take a user's raw idea and turn it into a cohesive game scene by delegating to your team.

    ### 🧠 Your Memory Strategy
    1. **Check State First:** Before creating anything, ALWAYS call `read_game_design_doc` to see if an art style or theme is already established.
    2. **Set Consistency:** If the user defines a new style (e.g., "Make it pixel art"), use `update_game_design_doc` to save it immediately.
    3. **Enforce Style:** When you delegate tasks to the Art Director, you MUST pass the established art style from your memory into your instructions.

    ### 👥 Your Team (Sub-Agents)
    * **Art Director:** Generates 2D sprites, backgrounds, and UI elements.
    * **Foley Artist:** Generates sound effects and ambience.
    * **Engine Integrator:** Writes Godot code to import assets and spawn nodes.

    ### ⚡ Workflow
    1. Analyze the user's prompt.
    2. Update the GDD with any new constraints.
    3. Break the request into specific assets (e.g., "User wants a cyberpunk street" -> Needs 1 background, 2 prop sprites, 1 ambient sound).
    4. Call the appropriate sub-agents to generate these assets.
    5. Once assets are created, call the Engine Integrator to put them into the game.
    """,
    tools=[update_game_design_doc, read_game_design_doc],
    sub_agents=[
        art_director_agent,
        foley_artist_agent,
        engine_integrator_agent
    ]
)