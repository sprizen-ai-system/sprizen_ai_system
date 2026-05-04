#!/bin/bash
pkill ollama
pkill -f ultron.py
sleep 2
ollama serve &
sleep 8
echo "Ollama ready!"
python3 /sdcard/sprizen/ultron.py
