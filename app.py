import os
import gradio as gr
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

MAPI = os.getenv("MISTRAL_API_KEY")

client = OpenAI(
    api_key=MAPI,
    base_url="https://api.mistral.ai/v1"
)

def transcribe_and_summarize(audio_file_path):
    if audio_file_path is None:
        return "No audio file provided", "No transcription available"

    with open(audio_file_path, "rb") as file:
        transcription_response = client.audio.transcriptions.create(
            model="voxtral-mini-latest",
            file=file,
            temperature=0.0,
            response_format="text"
        )

    transcription = transcription_response

    system_message = """You produce minutes of meetings from transcripts, with summary, key discussion points, takeaways and action items with owners, in markdown format without code blocks."""

    user_prompt = f"""Below is an extract transcript of a Denver council meeting.

Please write minutes in markdown without code blocks, including:

- a summary with attendees, location and date
- discussion points
- takeaways
- action items with owners

Transcription: {transcription}
"""

    analysis_response = client.chat.completions.create(
        model="mistral-small-latest",
        messages=[
            {"role": "system", "content": system_message},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.3,
        max_tokens=4000
    )

    meeting_minutes = analysis_response.choices[0].message.content
    return meeting_minutes, transcription

def process_audio(audio):
    if audio is None:
        return "⚠️ Please upload an audio file first.", "", ""
    minutes, transcription = transcribe_and_summarize(audio)
    return "✅ Processing complete!", minutes, transcription

# Clean CSS for better spacing
CSS = """
.gradio-container {
    max-width: 1400px !important;
    margin: auto !important;
    padding: 20px !important;
}

.main-header {
    text-align: center;
    margin-bottom: 30px;
    padding-bottom: 20px;
    border-bottom: 2px solid #e5e7eb;
}

.main-header h1 {
    font-size: 2.5em;
    margin-bottom: 10px;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.status-box {
    padding: 15px;
    border-radius: 10px;
    margin-top: 10px;
}

.upload-section {
    padding: 20px;
    border-radius: 10px;
}

button {
    width: 100% !important;
    margin-top: 20px !important;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
    border: none !important;
    padding: 12px !important;
    font-size: 16px !important;
    font-weight: 600 !important;
}

button:hover {
    transform: translateY(-2px);
    transition: all 0.3s ease;
}

.output-section {
    margin-top: 30px;
}
"""

with gr.Blocks(
    title="MeetingMind - AI Legislative Minutes Generator",
    css=CSS,
    theme=gr.themes.Soft()
) as demo:
    
    # Header
    gr.HTML("""
    <div class="main-header">
        <h1>🎙️ MeetingMind: AI Legislative Minutes Generator</h1>
        <p style="font-size: 1.2em; color: #6b7280;">Transform audio meetings into structured, actionable minutes</p>
    </div>
    """)
    
    # Main content area
    with gr.Row(equal_height=False):
        # Left column - Input
        with gr.Column(scale=1, min_width=350):
            gr.Markdown("### 📁 Upload Audio")
            audio_input = gr.File(
                label="Choose an audio file",
                file_types=[".mp3", ".wav", ".m4a", ".mp4"],
                type="filepath"
            )
            
            submit_btn = gr.Button("🚀 Generate Meeting Minutes", variant="primary", size="lg")
            
            gr.Markdown("""
            ---
            **📌 Supported formats:** MP3, WAV, M4A, MP4  
            **⚡ Powered by:** Voxtral-mini + Mistral Small  
            **💡 Tip:** Clear audio with minimal background noise works best
            """)
        
        # Right column - Status
        with gr.Column(scale=1, min_width=350):
            gr.Markdown("### 📊 Status")
            status = gr.Textbox(
                label="",
                interactive=False,
                placeholder="Waiting for audio file...",
                lines=4,
                show_label=False
            )
    
    # Results section
    gr.Markdown("---")
    gr.Markdown("## 📋 Results")
    
    with gr.Row():
        # Meeting Minutes column
        with gr.Column(scale=1):
            gr.Markdown("### 📝 Meeting Minutes")
            minutes_output = gr.Markdown(
                value="*Minutes will appear here after processing...*",
                elem_classes="output-section"
            )
        
        # Transcription column
        with gr.Column(scale=1):
            gr.Markdown("### 📄 Raw Transcription")
            transcription_output = gr.Textbox(
                label="",
                lines=25,
                interactive=False,
                placeholder="Raw transcription will appear here...",
                show_label=False
            )
    
    # Wire up the button
    submit_btn.click(
        process_audio,
        inputs=[audio_input],
        outputs=[status, minutes_output, transcription_output]
    )

if __name__ == "__main__":
    demo.launch()