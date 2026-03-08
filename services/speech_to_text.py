
import whisper
import tempfile

model = whisper.load_model("base")

def transcribe_audio(audio_bytes):
    with tempfile.NamedTemporaryFile(delete=False) as f:
        f.write(audio_bytes)
        name = f.name

    result = model.transcribe(name)
    return result["text"]
