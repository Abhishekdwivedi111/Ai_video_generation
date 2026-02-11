import os
import argparse
import asyncio
from dotenv import load_dotenv
from modules.script_generator import generate_script
from modules.voice_generator import generate_voiceover
from modules.media_fetcher import fetch_media
from modules.video_editor import create_video

# Load environment variables
dotenv_path = os.path.join(os.path.dirname(__file__), '.env')
load_dotenv(dotenv_path)

async def main():
    parser = argparse.ArgumentParser(description="AI Video Generator Pipeline")
    parser.add_argument("topic", type=str, help="Topic for the video")
    args = parser.parse_args()

    topic = args.topic
    print(f"🎬 Starting video generation pipeline for topic: '{topic}'")

    # Step 1: Generate Script
    print("\n📝 Generating script...")
    script_data = generate_script(topic)
    if not script_data:
        print("❌ Failed to generate script.")
        return
    
    script_text = script_data.get("script")
    search_terms = script_data.get("keywords", [])
    print(f"✅ Script generated: {script_text[:50]}...")
    print(f"🔍 Search terms: {search_terms}")

    # Step 2: Generate Voiceover
    print("\n🗣️ Generating voiceover...")
    audio_path = await generate_voiceover(script_text)
    if not audio_path:
        print("❌ Failed to generate voiceover.")
        return
    print(f"✅ Voiceover saved at: {audio_path}")

    # Step 3: Fetch Media
    print("\n🖼️ Fetching visuals...")
    media_files = fetch_media(search_terms, limit=5) # Get 5 items to cover the audio
    if not media_files:
        print("❌ Failed to fetch media.")
        return
    print(f"✅ Fetched {len(media_files)} media files.")

    # Step 4: Create Video
    print("\n🎥 Assembling video...")
    output_video = "final_video.mp4"
    success = create_video(audio_path, media_files, output_video)
    
    if success:
        print(f"\n✨ Video generation complete! Output saved to: {output_video}")
    else:
        print("\n❌ Video generation failed.")

if __name__ == "__main__":
    asyncio.run(main())
