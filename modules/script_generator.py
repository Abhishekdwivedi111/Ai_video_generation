import os
from groq import Groq
import json

def generate_script(topic):
    """
    Generates a script and keywords for a video topic using Groq API.
    """
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        print("Error: GROQ_API_KEY not found in environment variables.")
        return None

    client = Groq(api_key=api_key)

    prompt = f"""
    You are a professional video script writer. 
    Create a short, engaging video script (approx 30-40 seconds spoken) about the topic: "{topic}".
    The script should be ready for text-to-speech.
    
    Also, provide 5 specific search keywords or short phrases to find relevant stock footage/images for this script.
    
    Output STRICTLY in JSON format with two keys:
    1. "script": The text of the script.
    2. "keywords": A list of 5 strings for image search.
    
    Do not add any markdown formatting like ```json ... ```. Just the raw JSON string.
    """

    try:
        completion = client.chat.completions.create(
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            model="llama-3.3-70b-versatile",
            response_format={"type": "json_object"},
        )
        
        text = completion.choices[0].message.content.strip()
        data = json.loads(text)
        return data
    except Exception as e:
        print(f"Error generating script with Groq: {e}")
        return None
