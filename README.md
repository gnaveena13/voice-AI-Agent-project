
# Real-Time Multilingual Voice AI Agent

## Features
- Voice conversation system
- Speech-to-Text using Whisper
- Language Detection (English / Hindi / Tamil)
- Appointment booking
- Appointment cancellation
- Appointment rescheduling
- FastAPI backend
- WebSocket real-time pipeline
- Redis memory support
- Latency logging

## Run Project

Install dependencies

pip install -r requirements.txt

Run server

uvicorn backend.main:app --reload

WebSocket endpoint

ws://localhost:8000/voice

## Architecture

User Voice → STT → Language Detection → AI Agent → Tools → Appointment Scheduler → TTS → Audio Response
