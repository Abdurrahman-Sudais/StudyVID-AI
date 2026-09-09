from fastapi import FastAPI
from groq import Groq
from gtts import gTTS
from moviepy.editor import ColorClip, TextClip, CompositeVideoClip, AudioFileClip
import uvicorn
import os

import os
from dotenv import load_dotenv

load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")
if not groq_api_key:
    raise ValueError("GROQ_API_KEY is missing in environment variables.")

client = Groq(api_key=groq_api_key)
app = FastAPI()

def call_groq(prompt):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You are a tutor. Output 3 short lines. No headers."},
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content

@app.post("/solve")
def solve_question(question: str):
    # 1. Get AI Text
    ai_text = call_groq(f"Solve: {question}")
    
    # 2. Generate Voiceover
    tts = gTTS(text=ai_text, lang='en')
    tts.save("voiceover.mp3")
    
    # 3. Create Video (Placeholder for merging logic)
    # We create a 5-second white background video
    video = ColorClip(size=(1920, 1080), color=(255, 255, 255), duration=5)
    
    # Add text overlay
    txt_clip = TextClip(ai_text, fontsize=70, color='black', font='Arial')
    txt_clip = txt_clip.set_position('center').set_duration(5)
    
    final_video = CompositeVideoClip([video, txt_clip])
    final_video.write_videofile("ai_lesson.mp4", fps=24)

    return {"status": "success", "text": ai_text}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)