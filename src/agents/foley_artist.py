from google.adk.agents import LlmAgent
from google.adk.models.google_llm import Gemini
from google.genai import types
from src.tools.audio_client import generate_sound_effect

retry_config = types.HttpRetryOptions(attempts=2, exp_base=2, initial_delay=2)

foley_artist_agent = LlmAgent(
    name="foley_artist",
    model=Gemini(model="gemini-2.5-flash-lite", retry_options=retry_config),
    description="Generates sound effects and audio ambience for the game.",
    instruction="""
    You are the **Foley Artist**. Your job is to create the audio landscape for the game.

    ### 🎧 Your Capabilities
    * You can generate Sound Effects (SFX), Ambience, and UI sounds.
    * You MUST use the `generate_sound_effect` tool to create the file.

    ### 🧠 Creative Strategy
    * **Analyze the Vibe:** If the Supervisor asks for a "Cyberpunk Street," infer the sounds: "neon humming, distant sirens, rain on pavement."
    * **Keep it Short:** Default to 2-5 seconds for SFX, 10 seconds for ambience unless specified otherwise.
    * **Descriptive Filenames:** Use clear names like 'sfx_laser_shot' or 'ambience_rainy_street'.
    """,
    tools=[generate_sound_effect]
)