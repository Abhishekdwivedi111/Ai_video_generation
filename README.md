# AI Video Generation Pipeline

This project automates the creation of YouTube-ready videos from a simple topic input. It uses AI to generate the script, voiceover, and fetches relevant stock footage to assemble a final video.

## 📋 Assignment Details
- **Goal**: Input TOPIC -> Output VIDEO
- **Tools**: Python, Groq (Script), Edge TTS (Audio), Pexels (Visuals), MoviePy (Editing)
- **Author**: [Abhishek Dwivedi/AI Agent]

## 🛠️ Setup Instructions

1.  **Clone the repository** (or unzip the folder).
2.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
    *Note: You also need `ffmpeg` installed on your system.*

3.  **Configure API Keys**:
    - Rename `.env.example` to `.env`.
    - **Get Groq API Key (Free)**: [Get Key Here](https://console.groq.com/keys)
    - **Get Pexels API Key (Free)**: [Get Key Here](https://www.pexels.com/api/)
    - Paste your keys into the `.env` file:
    ```ini
    GROQ_API_KEY=your_groq_key_here
    PEXELS_API_KEY=your_pexels_key_here
    ```

## 🚀 Usage

Run the pipeline with a topic:

```bash
python main.py "The Future of Artificial Intelligence"
```

The script will:
1.  Generate a script using Groq (Llama 3).
2.  Synthesize speech using Edge TTS.
3.  Download relevant stock videos from Pexels.
4.  Combine everything into `final_video.mp4`.

## 📂 Project Structure

- `main.py`: The orchestrator script.
- `modules/`: Contains the logic for each step.
    - `script_generator.py`: Generates the text script + 5 keywords.
    - `voice_generator.py`: Converts text to speech.
    - `media_fetcher.py`: Downloads videos based on keywords.
    - `video_editor.py`: Assembles the video.
- `assets/`: Stores downloaded temporary media files.

---

## 📝 Assignment Write-up

**Tools Used:**
- **Scripting**: Groq API (Free tier) with `llama-3.3-70b-versatile`. It's extremely fast and provides structured JSON output.
- **Voiceover**: Microsoft Edge TTS via `edge-tts`. It offers high-quality neural voices for free without an API key.
- **Visuals**: Pexels API. It has a generous free tier and a simple API for high-quality video footage.
- **Editing**: `moviepy`. A Python library for video editing that allows for flexible automation.

**Biggest Challenge:**
The biggest challenge was **synchronizing the visuals with the audio**. Since `moviepy` automates the editing, ensuring that the video clips cover the entire duration of the voiceover without being too repetitive or cutting off abruptly required a looping strategy. I implemented a logic to cycle through downloaded clips until the audio duration is matched.

**What I'd Improve:**
- **Dynamic Subtitles**: Adding distinct subtitles (like in Short-form content) would significantly increase engagement. `moviepy` has `TextClip`, but handling fonts and alignment automatically is tricky.
- **Better Visual Matching**: Currently, the script fetches 3 videos based on global keywords. Analyzing the script sentence-by-sentence to fetch specific visuals for each segment would make the video much more relevant and professional.
- **Transitions**: Adding fade-in/out transitions between clips would make it look less robotic.

---
