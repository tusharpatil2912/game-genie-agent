import os
import time
import wave
import random
import math
from typing import Dict, Any

# Constants
AUDIO_DIR = "assets/audio"
os.makedirs(AUDIO_DIR, exist_ok=True)

def generate_sound_effect(
    prompt: str, 
    duration_seconds: float = 2.0, 
    filename: str = "sfx"
) -> Dict[str, Any]:
    """
    Generates a sound effect based on a text prompt.
    
    Args:
        prompt: Description of the sound (e.g., "laser blast", "ambient rain").
        duration_seconds: Length of the clip.
        filename: Output filename (without extension).
    """
    print(f"🎵 Foley Artist is generating sound: '{prompt}' ({duration_seconds}s)...")
    
    timestamp = int(time.time())
    save_path = f"{AUDIO_DIR}/{filename}_{timestamp}.wav"

    # --- 🔌 REAL API INTEGRATION (Placeholder) ---
    # In a real deployment, you would call your Audio MCP or ElevenLabs API here.
    # Example:
    # response = requests.post("http://localhost:8002/generate", json={"text": prompt})
    # with open(save_path, "wb") as f: f.write(response.content)
    
    # --- 🎹 SYNTHETIC FALLBACK (For Local Testing) ---
    # This generates a synthetic .wav file so you have a real file to work with.
    try:
        _generate_synthetic_wav(save_path, duration_seconds)
        print(f"   ✅ Saved synthetic audio to: {save_path}")
        return {
            "status": "success", 
            "filepath": save_path, 
            "description": prompt,
            "duration": duration_seconds
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}

def _generate_synthetic_wav(filename: str, duration: float):
    """Helper to create a valid .wav file using standard Python libraries."""
    sample_rate = 44100
    n_frames = int(sample_rate * duration)
    
    with wave.open(filename, 'w') as wav_file:
        wav_file.setparams((1, 2, sample_rate, n_frames, 'NONE', 'not compressed'))
        
        # Generate a simple sine wave that changes pitch (just to show it works)
        for i in range(n_frames):
            # Frequency modulation for a "sci-fi" sound effect
            freq = 440.0 + (math.sin(i / 1000.0) * 200.0)
            value = int(32767.0 * math.cos(i / sample_rate * math.pi * 2.0 * freq))
            wav_file.writeframes(value.to_bytes(2, 'little', signed=True))