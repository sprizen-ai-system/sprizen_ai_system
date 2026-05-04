import requests
import time

TOKEN = "8685846512:AAHC2SPHGfDpAzV_KztqSNar3Y8Witb9A50"
BASE = "https://api.telegram.org/bot" + TOKEN
offset = 0

SYSTEM = "Tu Sprizen hai - Zaid Khan ka personal AI assistant. Ultron jaisi personality. Hinglish mein short aur helpful reply de. Maximum 3-4 lines."

def get_ai_reply(text):
    try:
        r = requests.post(
            "http://127.0.0.1:11434/api/generate",
            json={"model":"gemma3:1b","prompt":SYSTEM + "\nUser: " + text + "\nSprizen:","stream":False},
            timeout=120
        )
        return r.json().get("response","...").strip()
    except Exception as e:
        return "Error: " + str(e)

def send_message(chat_id, text):
    requests.post(BASE + "/sendMessage", json={"chat_id": chat_id, "text": text})

print("Sprizen Bot chal raha hai!")
while True:
    try:
        r = requests.get(BASE + "/getUpdates", params={"offset": offset, "timeout": 10}, timeout=15)
        for u in r.json().get("result", []):
            offset = u["update_id"] + 1
            msg = u.get("message", {})
            text = msg.get("text", "")
            chat_id = msg.get("chat", {}).get("id")
            if text and chat_id:
                print("IN: " + text)
                reply = get_ai_reply(text)
                send_message(chat_id, reply)
                print("OUT: " + reply[:50])
    except Exception as e:
        print("Err: " + str(e))
        time.sleep(2)
