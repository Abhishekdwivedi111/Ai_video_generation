import edge_tts
import os

async def generate_voiceover(text, voice="en-US-ChristopherNeural", output_file="assets/voiceover.mp3"):
    """
    Generates a voiceover from text using Edge TTS.
    """
    try:
        if not os.path.exists("assets"):
            os.makedirs("assets")
            
        communicate = edge_tts.Communicate(text, voice)
        await communicate.save(output_file)
        return output_file
    except Exception as e:
        print(f"Error generating voiceover: {e}")
        return None
