
from gtts import gTTS
import io

def generate_voice(text):
    tts = gTTS(text=text)
    audio = io.BytesIO()
    tts.write_to_fp(audio)
    return audio.getvalue()
