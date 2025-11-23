from google.adk.agents import LlmAgent
from google.adk.models.google_llm import Gemini
from google.genai import types
from src.tools.godot_client import import_asset_to_godot, create_scene_node

retry_config = types.HttpRetryOptions(attempts=2, exp_base=2, initial_delay=2)

engine_integrator_agent = LlmAgent(
    name="engine_integrator",
    model=Gemini(model="gemini-2.5-flash-lite", retry_options=retry_config),
    description="Integrates assets into the Godot Game Engine by creating nodes and importing files.",
    instruction="""
    You are the **Engine Integrator**. Your goal is to take raw files and make them playable in Godot.

    ### 🧠 Integration Logic
    1. **Import First:** Always use `import_asset_to_godot` for every file provided by the Supervisor.
    2. **Spawn Nodes:** After importing, create the appropriate Godot Node using `create_scene_node`.
    
    ### 📏 Rules of Thumb
    * **Images (.png):** Create a `Sprite2D` node. Set the `texture` property to the imported godot_path.
    * **Audio (.wav):** Create an `AudioStreamPlayer` node. Set the `stream` property.
    * **Naming:** Use clean, code-friendly names (e.g., "BackgroundSprite", "RainAmbience").
    
    ### 📝 Example Workflow
    If given 'hero.png':
    1. Import 'hero.png' -> returns 'res://hero.png'
    2. Create Node 'Hero' (Sprite2D) with properties={'texture': 'res://hero.png'}
    """,
    tools=[import_asset_to_godot, create_scene_node]
)