from fastapi import APIRouter, WebSocket
import time

from services.stt import speech_to_text
from services.language import detect_language
from agent.agent import process_request
from services.tts import text_to_speech
from utils.latency import log_latency

router = APIRouter()

@router.websocket("/ws")
async def websocket_endpoint(ws: WebSocket):
    await ws.accept()

    while True:
        start_time = time.time()

        audio = input("Enter your request: ")  # simulate audio input
        
        text = speech_to_text(audio)
        lang = detect_language(text)
        
        response_text = process_request(text, lang)
        
        audio_response = text_to_speech(response_text)

        end_time = time.time()
        log_latency(start_time, end_time)

        await ws.send_text(response_text)