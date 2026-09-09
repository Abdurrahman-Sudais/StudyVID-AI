# StudyVID AI

A prototype application that generates educational explainer videos from user questions using AI text generation, text-to-speech, and automated video rendering.

## ✨ Features

- **AI Tutor Responses**: Uses the Groq API (Llama 3) to generate concise, helpful answers to student questions.
- **Text-to-Speech**: Converts the generated explanation into spoken audio using `gTTS`.
- **Automated Video Generation**: Uses `moviepy` and `OpenCV` to render whiteboard-style explainer videos with the synthesized audio.
- **FastAPI Backend**: Exposes a simple REST endpoint to submit questions and generate videos.

## 🛠️ Tech Stack

- **Python**
- **FastAPI** & **Uvicorn**
- **Groq API** (Llama 3 model)
- **gTTS** (Google Text-to-Speech)
- **MoviePy** & **OpenCV** (Video processing)
- **python-dotenv**

## 📁 Project Structure

```text
StudyVID-AI/
├── main.py            # FastAPI server and core logic
├── studyVid_test.py   # Test script for video generation via OpenCV
└── README.md
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- A [Groq API Key](https://console.groq.com/keys)

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/Abdurrahman-Sudais/StudyVID-AI.git
   cd StudyVID-AI
   ```

2. Install the required dependencies:
   ```bash
   pip install fastapi uvicorn groq gTTS moviepy python-dotenv opencv-python numpy
   ```

## ⚙️ Configuration

Create a `.env` file in the root directory and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key_here
```

> **Important:** Never commit your `.env` file or hardcode your API key into the source files.

## ▶️ Usage

Start the FastAPI development server:
```bash
uvicorn main:app --reload
```

Once running, you can send a `POST` request to the `/solve` endpoint with a question. The application will query Groq, generate an audio voiceover, and output an `ai_lesson.mp4` video.

You can also run the standalone OpenCV video generation test:
```bash
python studyVid_test.py
```

## 👨🏽‍💻 Author

**Abdurrahman Sudais**

- GitHub: [https://github.com/Abdurrahman-Sudais](https://github.com/Abdurrahman-Sudais)
- Portfolio: [https://call-him-sudais.vercel.app](https://call-him-sudais.vercel.app)
