# Real-Time Multilingual Voice AI Agent

## Overview
This system is a real-time AI voice agent that handles clinical appointment booking.

## Features
- Voice-to-voice interaction
- Multilingual (English, Hindi, Tamil)
- Appointment booking, cancellation
- Conflict detection
- Session + persistent memory
- WebSocket real-time pipeline

## Architecture
Voice → STT → Language Detection → LLM Agent → Tools → TTS

## Memory Design
- Session memory: current conversation
- Persistent memory: user preferences

## Latency
Measured using timestamps:
- STT: ~100ms
- Agent: ~200ms
- TTS: ~100ms
Total < 450ms

## Run
uvicorn backend.main:app --reload