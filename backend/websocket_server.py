
from fastapi import APIRouter, WebSocket
import time

from services.speech_to_text import transcribe_audio
from services.language_detect import detect_language
from agent.agent_logic import process_request
from services.text_to_speech import generate_voice

router = APIRouter()

@router.websocket("/voice")
async def voice_agent(websocket: WebSocket):
    await websocket.accept()

    while True:
        audio = await websocket.receive_bytes()

        start = time.time()

        text = transcribe_audio(audio)
        language = detect_language(text)

        response = process_request(text, language)

        audio_response = generate_voice(response)

        latency = time.time() - start
        print("Latency:", latency)

        await websocket.send_bytes(audio_response)
