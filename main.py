import os
import asyncio
import logging
from dotenv import load_dotenv

from google.genai import types

# Load API Keys from .env
load_dotenv()

# Import the Supervisor (The Entry Point)
from src.agents.supervisor import supervisor_agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService

# Setup simple logging to see the agents thinking
logging.basicConfig(level=logging.INFO, format='%(message)s')

async def main():
    print("🎮 GameGenie: The Infinite Asset Studio")
    print("=======================================")
    
    if not os.environ.get("GOOGLE_API_KEY"):
        print("❌ Error: GOOGLE_API_KEY not found in .env file.")
        return

    # Initialize Runner
    session_service = InMemorySessionService()
    runner = Runner(
        app_name="gamegenie",
        agent=supervisor_agent, 
        session_service=session_service
    )
    
    # Interactive Loop
    session_id = "game_session_01"
    user_id = "developer"
    
    print(f"✨ Initializing Session: {session_id}...")
    
    # --- THIS WAS MISSING ---
    await session_service.create_session(
        app_name="gamegenie",
        user_id=user_id,
        session_id=session_id
    )
    
    print(f"✨ Session Started: {session_id}")
    print("💬 Type your game idea below (or 'quit' to exit)\n")

    while True:
        try:
            user_input = input("User > ")
            if user_input.lower() in ["quit", "exit"]:
                break
                
            print("\n🧞‍♂️ GameGenie is working... (This may take a moment)\n")

            # --- WRAP THE INPUT HERE ---
            # The Runner needs a formal Content object, not just a string
            user_msg = types.Content(
                role="user",
                parts=[types.Part(text=user_input)]
            )
            
            # Run the agent pipeline
            async for event in runner.run_async(
                session_id=session_id, 
                user_id="developer", 
                new_message=user_msg
            ):
                # Print the final response from the Supervisor
                if event.is_final_response and event.content:
                    print(f"\n🤖 GameGenie > {event.content.parts[0].text}")
                    print("-" * 50)
                    
        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    asyncio.run(main())