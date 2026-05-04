import os
import requests

def generate_voiceover(script_text, output_path="output/ugc_voice.mp3"):
    print("🗣️ Step 2: Generating realistic voiceover...")
    
    url = "https://api.elevenlabs.io/v1/text-to-speech/21m00Tcm4TlvDq8ikWAM" # Rachel Voice
    headers = {
        "Accept": "audio/mpeg",
        "Content-Type": "application/json",
        "xi-api-key": os.getenv("ELEVENLABS_API_KEY")
    }
    data = {
        "text": script_text,
        "model_id": "eleven_monolingual_v1",
        "voice_settings": {"stability": 0.4, "similarity_boost": 0.7} # Lower stability makes it sound more casual/human
    }
    
    response = requests.post(url, json=data, headers=headers)
    
    with open(output_path, "wb") as f:
        f.write(response.content)
    
    print(f"   ✅ Audio saved to {output_path}")
    return output_path