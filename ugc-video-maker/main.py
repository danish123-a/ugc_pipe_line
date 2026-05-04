import os
from dotenv import load_dotenv

# Import modules
from vision import analyze_product_and_write
from voice import generate_voiceover
from video import generate_ugc_video
from editor import merge_assets

load_dotenv()

def run_pipeline():
    print("🚀 Starting UGC Video Pipeline...\n")
    
    # Ensure output folder exists
    if not os.path.exists('output'):
        os.makedirs('output')
        
    # User Input
    product_image_url = input("🔗 Paste the public URL of a product photo: ")
    print("\n")
    
    # Run the chain
    ai_data = analyze_product_and_write(product_image_url)
    
    print(f"\n📝 Script: {ai_data['voiceover']}")
    print(f"🎨 Visual: {ai_data['video_prompt']}\n")
    
    audio_file = generate_voiceover(ai_data['voiceover'])
    video_file = generate_ugc_video(ai_data['video_prompt'], product_image_url)
    
    if audio_file and video_file:
        merge_assets(video_file, audio_file)

if __name__ == "__main__":
    run_pipeline()