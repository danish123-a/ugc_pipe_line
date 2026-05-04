import os
import time
import requests
from lumaai import LumaAI

def generate_ugc_video(video_prompt, image_url, output_path="output/raw_video.mp4"):
    print("🎥 Step 3: Animating product into video (This takes 1-3 minutes)...")
    
    client = LumaAI(auth_token=os.getenv("LUMAAI_API_KEY"))
    
    # Send the image and prompt to Luma
    generation = client.generations.create(
        prompt=video_prompt,
        keyframes={"frame0": {"type": "image", "url": image_url}}
    )
    
    # Poll until the video is finished rendering
    while True:
        gen_status = client.generations.get(id=generation.id)
        
        if gen_status.state == "completed":
            video_url = gen_status.assets.video
            print("   ✅ Render complete! Downloading...")
            
            # Download the video file
            video_data = requests.get(video_url).content
            with open(output_path, "wb") as f:
                f.write(video_data)
            return output_path
            
        elif gen_status.state == "failed":
            print(f"   ❌ Video generation failed: {gen_status.failure_reason}")
            return None
            
        time.sleep(5) # Wait 5 seconds before checking again