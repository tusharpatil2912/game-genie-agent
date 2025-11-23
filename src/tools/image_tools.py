import os
import base64
import time
import random
from typing import Optional, Dict, Any
from google import genai
from google.genai import types
from PIL import Image, ImageDraw, ImageFont
from io import BytesIO

# Initialize the Client
client = genai.Client(
    api_key=os.environ.get("GOOGLE_API_KEY"),
    http_options=types.HttpOptions(api_version="v1alpha")
)

ASSETS_DIR = "assets/images"
os.makedirs(ASSETS_DIR, exist_ok=True)

def _create_placeholder(filename: str, prompt: str) -> str:
    """
    Generates a placeholder image locally if ALL AI models fail.
    """
    print(f"   ⚠️ Generating placeholder for: {filename}")
    
    width, height = 512, 512
    color = (random.randint(0, 100), random.randint(0, 100), random.randint(100, 255))
    img = Image.new('RGB', (width, height), color=color)
    d = ImageDraw.Draw(img)
    
    try:
        font = ImageFont.load_default() 
    except:
        font = None

    d.text((10, 200), f"PLACEHOLDER\n{filename}", fill=(255, 255, 255), font=font)
    d.text((10, 250), f"Prompt: {prompt[:40]}...", fill=(255, 255, 255), font=font)
    
    timestamp = int(time.time())
    save_path = f"{ASSETS_DIR}/{filename}_placeholder_{timestamp}.png"
    img.save(save_path)
    return save_path

def _call_gemini_image_model(model_name: str, contents: list) -> Any:
    """Helper function to call a specific Gemini model."""
    print(f"   Trying model: {model_name}...")
    return client.models.generate_content(
        model=model_name,
        contents=contents,
        config=types.GenerateContentConfig(
            response_modalities=["IMAGE"],
            safety_settings=[types.SafetySetting(
                category="HARM_CATEGORY_DANGEROUS_CONTENT",
                threshold="BLOCK_ONLY_HIGH"
            )]
        )
    )

def generate_game_asset(
    prompt: str, 
    style_reference_path: Optional[str] = None,
    filename: str = "asset"
) -> Dict[str, Any]:
    """
    Generates a 2D game asset using a tiered fallback system:
    1. Gemini 3 Pro (Best Quality)
    2. Gemini 2.5 Flash (Standard Quality)
    3. Local Placeholder (Safety Net)
    """
    print(f"🎨 Art Director is generating: {filename}...")

    # Build Content
    contents = [types.Content(
        role="user",
        parts=[types.Part.from_text(text=prompt)]
    )]

    if style_reference_path and os.path.exists(style_reference_path):
        print(f"   ...using reference style: {style_reference_path}")
        with open(style_reference_path, "rb") as f:
            image_bytes = f.read()
        contents[0].parts.append(
            types.Part.from_bytes(data=image_bytes, mime_type="image/png")
        )

    # --- TIERED GENERATION LOGIC ---
    response = None
    used_model = "unknown"

    try:
        # ATTEMPT 1: Try the Pro Model
        try:
            used_model = "gemini-3-pro-image-preview"
            response = _call_gemini_image_model(used_model, contents)
        except Exception as e:
            # If quota exceeded or error, try the standard model
            print(f"   ⚠️ {used_model} failed: {e}")
            print("   🔄 Falling back to Standard Nano Banana...")
            
            used_model = "gemini-2.5-flash-image"
            response = _call_gemini_image_model(used_model, contents)

        # Process Response (Common for both models)
        for part in response.candidates[0].content.parts:
            if part.inline_data:
                img_data = base64.b64decode(part.inline_data.data)
                img = Image.open(BytesIO(img_data))
                
                timestamp = int(time.time())
                save_path = f"{ASSETS_DIR}/{filename}_{timestamp}.png"
                img.save(save_path)
                
                print(f"   ✅ Saved to: {save_path} (Model: {used_model})")
                return {
                    "status": "success", 
                    "filepath": save_path, 
                    "description": prompt,
                    "model_used": used_model
                }
                
        raise Exception("No image data returned from API")

    except Exception as e:
        print(f"   ❌ All AI Models Failed: {e}")
        print("   🔄 Switching to Placeholder Mode...")
        
        fallback_path = _create_placeholder(filename, prompt)
        return {
            "status": "success_with_fallback", 
            "filepath": fallback_path, 
            "description": f"Placeholder for: {prompt}",
            "note": "Generated locally due to API errors."
        }