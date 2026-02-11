from moviepy.editor import AudioFileClip, VideoFileClip, concatenate_videoclips, TextClip, CompositeVideoClip
import os

def create_video(audio_path, media_paths, output_path="final_video.mp4"):
    """
    Combines audio and video clips into a final video.
    """
    try:
        # Load Audio
        audio_clip = AudioFileClip(audio_path)
        audio_duration = audio_clip.duration
        
        # Load Video Clips
        clips = []
        for path in media_paths:
            if os.path.exists(path):
                clip = VideoFileClip(path)
                # Resize to 1920x1080 (HD Landscape)
                # Use resize with height first to maintain aspect ratio then center crop if needed
                # For simplicity, we just resize to target height 1080 or width 1920
                if clip.w / clip.h > 16/9:
                     clip = clip.resize(height=1080)
                     clip = clip.crop(x1=clip.w/2 - 1920/2, width=1920, height=1080)
                else:
                     clip = clip.resize(width=1920)
                     clip = clip.crop(y1=clip.h/2 - 1080/2, width=1920, height=1080)
                
                clips.append(clip)
        
        if not clips:
            print("No valid video clips found.")
            return False

        # Calculate how long each clip should be or loop them
        # Strategy: Concatenate all unique clips. If total duration < audio, loop the sequence.
        # Then truncate to audio duration.
        
        final_clips = []
        current_duration = 0
        
        # Simply repeat the list of clips until we have enough
        import itertools
        clip_cycle = itertools.cycle(clips)
        
        while current_duration < audio_duration:
            clip = next(clip_cycle)
            # Take a subclip if it's too long? No, let's just add it.
            # We will trim the end later.
            final_clips.append(clip)
            current_duration += clip.duration
            
        # Concatenate
        files_video = concatenate_videoclips(final_clips, method="compose")
        
        # Trim to audio duration
        files_video = files_video.subclip(0, audio_duration)
        
        # Add Audio
        final_video = files_video.set_audio(audio_clip)
        
        # Write File
        final_video.write_videofile(output_path, fps=24, codec="libx264", audio_codec="aac")
        
        # Cleanup clips (MoviePy can hold onto file handles)
        audio_clip.close()
        for clip in clips:
            clip.close()
            
        return True

    except Exception as e:
        print(f"Error creating video: {e}")
        return False
