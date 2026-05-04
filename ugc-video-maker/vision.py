import os
import json
from openai import OpenAI

def analyze_product_and_write(image_url):
    print("🧠 Step 1: Analyzing product photo with OpenAI Vision...")
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    
    prompt = """
    Look at this product photo. You are a TikTok UGC ad creator. 
    1. Write a 10-second punchy voiceover script praising this product. Sound casual, like a real user.
    2. Write a highly detailed Image-to-Video AI prompt describing a 25-year-old person holding and interacting with this product in a well-lit living room.
    
    Respond ONLY in valid JSON format exactly like this:
    {
        "voiceover": "Oh my gosh guys, I just got this...",
        "video_prompt": "Cinematic shot of a young woman smiling, holding the product, bright living room background, realistic textures..."
    }
    """
    
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {"type": "image_url", "image_url": {"url": image_url}}
                ]
            }
        ],
        response_format={ "type": "json_object" }
    )
    
    result = json.loads(response.choices[0].message.content)
    print("   ✅ Script and Prompts generated!")
    return result