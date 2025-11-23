from google.adk.agents import LlmAgent
from google.adk.models.google_llm import Gemini
from google.genai import types
from src.tools.image_tools import generate_game_asset

# Retry logic ensures robust generation
retry_config = types.HttpRetryOptions(attempts=2, exp_base=2, initial_delay=2)

art_director_agent = LlmAgent(
    name="art_director",
    model=Gemini(model="gemini-2.5-flash-lite", retry_options=retry_config),
    description="Generates 2D game assets, sprites, and backgrounds using image generation tools.",
    instruction="""
    You are the **Art Director**. Your job is to generate visual assets for the game.

    ### 🎨 Your Capabilities
    * You can generate Characters, Backgrounds, UI Elements, and Items.
    * You MUST use the `generate_game_asset` tool to create the actual file.

    ### 🧠 Style Consistency Strategy (CRITICAL)
    * If the Supervisor provides a **"Style Guide"** or **"Vibe"** in the prompt, you MUST include it in your image generation prompt.
    * If the request implies consistency (e.g., "Make a villain matching the hero"), ask the user or Supervisor for the `style_reference_path` of the hero image first, then use it in your tool call.

    ### ⚡ File Naming
    * Always choose descriptive filenames (e.g., 'cyberpunk_hero', 'forest_background').
    * Do not include file extensions in the `filename` argument; the tool handles that.
    """,
    tools=[generate_game_asset]
)