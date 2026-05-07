# 🎙️ MeetingMind — AI Legislative Minutes Generator

> Transform raw council audio recordings into structured, actionable meeting minutes using **Voxtral** speech-to-text and **Mistral** language models.

[![Live Demo](https://img.shields.io/badge/🤗%20HuggingFace-Live%20Demo-yellow)](https://huggingface.co/spaces/Karthikb87/MeetingMind-Minutes_Generator)
[![Python](https://img.shields.io/badge/Python-3.11+-blue)](https://www.python.org/)
[![Gradio](https://img.shields.io/badge/Gradio-6.14-orange)](https://gradio.app/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green)](LICENSE)

---

## 📸 Overview

MeetingMind is a local web application built with **Gradio** that automates the end-to-end workflow of transcribing audio recordings and generating professional meeting minutes — specifically designed for legislative and council meetings.

Upload an audio file → get a clean transcript + formatted minutes in seconds.
<img width="1882" height="802" alt="image" src="https://github.com/user-attachments/assets/726de78d-0406-4ea2-b64d-02fcc8ef05cf" />


---

## ✨ Features

- 🎤 **Audio Transcription** via `voxtral-mini-latest` (Mistral's speech model)
- 📝 **Minutes Generation** via `mistral-small-latest` with structured markdown output
- 📋 **Structured Output** — summary, discussion points, takeaways, and action items with owners
- 🖥️ **Clean Gradio UI** with real-time status feedback
- 🔒 **Privacy-first** — audio is not stored after processing

---

## 🗂️ Project Structure

```
MeetingMind-Minutes_Generator/
├── app.py               # Main application
├── .env                 # API keys (not committed)
├── requirements.txt     # Python dependencies
└── README.md
```

---

## ⚙️ Setup

### 1. Clone the repository

```bash
git clone https://github.com/your-username/MeetingMind-Minutes_Generator.git
cd MeetingMind-Minutes_Generator
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
source venv/bin/activate        # macOS/Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up your API key

Create a `.env` file in the project root:

```env
MISTRAL_API_KEY=your_mistral_api_key_here
```

Get your key at [console.mistral.ai](https://console.mistral.ai).

### 5. Run the app

```bash
python app.py
```

Then open `http://localhost:7860` in your browser.

---

## 📦 Requirements

```
openai>=1.30.0
python-dotenv>=1.0.0
gradio>=4.0.0
```

> The app uses the `openai` SDK pointed at Mistral's API-compatible endpoint (`https://api.mistral.ai/v1`).

---

## 🎯 Usage

1. Launch the app with `python app.py`
2. Upload an audio file (`.mp3`, `.wav`, `.m4a`, or `.mp4`)
3. Click **Generate Meeting Minutes**
4. View the raw transcript and formatted minutes side by side
5. Copy or save the markdown minutes as needed

---

## 🔊 Supported Audio Formats

| Format | Extension |
|--------|-----------|
| MP3    | `.mp3`    |
| WAV    | `.wav`    |
| M4A    | `.m4a`    |
| MP4    | `.mp4`    |

> **Tip:** Clear audio with minimal background noise produces the best transcription results.

---

## 🤖 Models Used

| Task            | Model                  | Provider |
|-----------------|------------------------|----------|
| Transcription   | `voxtral-mini-latest`  | Mistral  |
| Summarisation   | `mistral-small-latest` | Mistral  |

**Parameters:**
- STT temperature: `0.0` (deterministic transcription)
- LLM temperature: `0.3` (consistent but natural output)
- Max output tokens: `4,000`

---

## 📄 Output Format

Generated minutes are returned as clean **Markdown** and include:

- **Summary** — date, location, and attendees
- **Discussion Points** — key topics covered
- **Takeaways** — conclusions and decisions reached
- **Action Items** — tasks with assigned owners
<img width="1658" height="834" alt="image" src="https://github.com/user-attachments/assets/ed792edf-9f44-45a5-8886-be90e72b81d2" />

---

## 🛠️ Known Limitations

- The `temperature` parameter in audio transcriptions may not be supported by all Mistral endpoint versions and could be silently ignored.
- No authentication or session management — intended for local/single-user use.
- Very long recordings may hit `max_tokens` limits on the summarisation step.

---

## 🔐 Environment Variables

| Variable          | Description                        | Required |
|-------------------|------------------------------------|----------|
| `MISTRAL_API_KEY` | Your Mistral API key               | ✅ Yes   |

---

## 🤝 Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you'd like to change.

---

## 📜 License

[MIT](LICENSE)

---

<p align="center">Built with 🎙️ Voxtral + 🧠 Mistral + 🐾 Gradio</p>
