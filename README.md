# 🧞‍♂️ GameGenie: The Infinite Asset Studio

**Winner / Entry for the Google & Kaggle AI Agents Intensive Capstone (Freestyle Track)**

GameGenie is an autonomous multi-agent system that acts as a "Game Studio in a Box." It allows developers to describe a game scene in plain English, and a team of specialized AI agents automatically generates consistent 2D sprites, sound effects, and the integration code for the Godot Game Engine.

---

## 🏗️ Architecture

GameGenie uses a **Hub-and-Spoke** multi-agent architecture powered by Google's Agent Development Kit (ADK).

```mermaid
flowchart TD
    User([User]) -->|Prompt| Supervisor[🧠 Supervisor Agent]
    Supervisor -->|Delegate| Art[🎨 Art Director]
    Supervisor -->|Delegate| Audio[🎵 Foley Artist]
    Supervisor -->|Delegate| Code[🛠️ Engine Integrator]
    
    Art -->|Gemini Nano Banana| Assets[📂 Assets Folder]
    Audio -->|Audio MCP| Assets
    Code -->|Godot MCP| GameEngine[🎮 Godot Engine]
```

## 🤖 The Agent Team
- 🧠 Supervisor Agent (The Brain): Analyzes user prompts (e.g., "Cyberpunk street scene"), maintains style consistency (Session State), and delegates tasks.

- 🎨 Art Director Agent: Specializes in 2D asset generation using Gemini Nano Banana (gemini-3-pro-image). It uses reference images to ensure style consistency across sprites.

- 🎵 Foley Artist Agent: Generates custom sound effects (SFX) using an MCP Client connected to audio generation models.

- 🛠️ Engine Integrator Agent: Writes GDScript and uses a local Godot MCP Server to import assets and spawn nodes directly into the active game scene.

## ✨ Key Features
- Consistent Art Direction: Uses Gemini's reference_images capability to keep character designs uniform.

- Multi-Modal Generation: Creates both Visuals (Images) and Audio (WAV) simultaneously.

- Agent-to-Agent (A2A) Protocol: Modular design allows the Audio and Code agents to run as independent microservices.

- Live Engine Integration: Doesn't just dump files; it actually puts them into your game engine.

## 🚀 Getting Started
### Prerequisites
- Python 3.11+ (Tested on 3.13 Windows)

- A Google Cloud Project with Vertex AI enabled

- API Keys for Gemini and (Optional) Audio Providers

### Installation
- Clone the repository:

```Bash
git clone [https://github.com/yourusername/gamegenie.git](https://github.com/yourusername/gamegenie.git)
cd gamegenie
```
- Install dependencies:

```Bash
pip install -r requirements.txt
```
- Configure Environment: Create a .env file in the root directory:

```Ini, TOML
GOOGLE_API_KEY="your_gemini_api_key"
GOOGLE_CLOUD_PROJECT="your_gcp_project_id"
GOOGLE_CLOUD_LOCATION="us-central1"
```

## 🕹️ Usage
1. Start the System
Run the main entry point to launch the supervisor agent:

```Bash
python main.py
```

2. Interact
Type your request in the terminal (or connected UI):

"Make a pixel-art style main character named 'Neon' who wears a trench coat. Also generate a rainy mood sound."

3. Deployment (Cloud)
To deploy the supervisor agent to Vertex AI Agent Engine:

```Bash
adk deploy agent_engine \
  --project=$GOOGLE_CLOUD_PROJECT \
  --region=$GOOGLE_CLOUD_LOCATION \
  . \
  --agent_engine_config_file=.agent_engine_config.json
```

## 📂 Project Structure
```Plaintext
gamegenie/
├── agent.py                    # Main ADK entry point
├── src/
│   ├── agents/                 # Agent definitions
│   │   ├── supervisor.py       # Orchestration logic
│   │   ├── art_director.py     # Image generation logic
│   │   └── ...
│   └── tools/                  # Tool definitions
│       ├── image_tools.py      # Gemini Nano Banana wrapper
│       └── godot_client.py     # MCP Client for Godot
├── assets/                     # Generated outputs
└── requirements.txt            # Dependencies
```

## 🏆 Judging Criteria Checklist
[x] Multi-Agent System: Sequential & Parallel workflows implemented.

[x] Tool Use: Custom Image Gen and MCP Clients.

[x] Memory/State: Session state used for "Art Style" persistence.

[x] Deployment: Ready for Vertex AI Agent Engine.

## License: MIT