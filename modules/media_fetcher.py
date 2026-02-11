import os
import requests
import random

def fetch_media(keywords, limit=3):
    """
    Fetches stock videos from Pexels based on keywords.
    """
    PEXELS_API_KEY = os.getenv("PEXELS_API_KEY")
    if not PEXELS_API_KEY:
        print("Error: PEXELS_API_KEY not found in environment variables.")
        return []

    media_paths = []
    headers = {"Authorization": PEXELS_API_KEY}
    
    # Ensure assets directory exists
    if not os.path.exists("assets"):
        os.makedirs("assets")

    # Try to find a video for each keyword, or just pick random keywords
    # to get variety
    search_query = " ".join(keywords[:2]) # simplistic search with top 2 keywords
    
    # 1. Search for Videos
    url = f"https://api.pexels.com/videos/search?query={search_query}&per_page={limit}&orientation=landscape"
    
    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            data = response.json()
            videos = data.get("videos", [])
            
            for i, video in enumerate(videos):
                # Get the best quality video file (usually the first one or high res)
                # Pexels returns a list of video_files. Let's find a compatible one (mp4, hd)
                video_files = video.get("video_files", [])
                best_video = None
                for vf in video_files:
                     # Prefer HD (1280x720 or 1920x1080)
                    if vf.get("width") >= 1280 and vf.get("file_type") == "video/mp4":
                        best_video = vf
                        break
                
                if not best_video and video_files:
                    best_video = video_files[0]
                
                if best_video:
                    download_url = best_video.get("link")
                    video_filename = f"assets/video_{i}.mp4"
                    
                    # Download
                    print(f"Downloading video {i+1}...")
                    video_data = requests.get(download_url).content
                    with open(video_filename, "wb") as f:
                        f.write(video_data)
                    
                    media_paths.append(video_filename)
        else:
            print(f"Pexels API Error: {response.status_code} - {response.text}")
            
    except Exception as e:
        print(f"Error fetching media: {e}")

    return media_paths
