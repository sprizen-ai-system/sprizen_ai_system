#!/bin/bash
echo "Starting Ollama..."
ollama serve &
sleep 5
echo "Starting Ultron..."
python3 /sdcard/sprizen/ultron.py
