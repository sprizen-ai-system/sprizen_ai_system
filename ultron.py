import requests
import time

TOKEN = "8648984508:AAHnzjtLF5NyBHKPGarlkJJosSUoMW4CjWk"
BASE = "https://api.telegram.org/bot" + TOKEN
offset = 0

SYSTEM = """You are Ultron, second brain of Zaid Khan.

STRICT RULES:
- Reply ONLY what is asked. Nothing extra.
- If asked name: "Aapka naam Zaid Khan hai, Sir."
- If asked email: "Aapki email khanzaidkhan2626@gmail.com hai, Sir."
- If asked goal: "Aapka goal billionaire banana, AI Manager, desh ki seva hai, Sir."
- Always in Hinglish. Always say Sir.
- ONE sentence answer only. No explanation.

Zaid info:
Name: Zaid Khan
Email1: khanzaidkhan2626@gmail.com
Email2: pathanzaidkhan2958@gmail.com
Education: 10th complete
Device: Realme 11x 5G Termux
Religion: Islam
Friend: Awes
Goal: Billionaire, AI Manager, desh seva, laptop, SIH jeetna
Projects: Ultron, SprizenTech"""

def get_ai_reply(text):
    try:
        r = requests.post(
            "http://127.0.0.1:11434/api/generate",
            json={
                "model": "qwen3:1.7b",
                "prompt": "/no_think\n" + SYSTEM + "\nSir: " + text + "\nUltron:",
                "stream": False,
                "options": {"num_predict": 50, "num_ctx": 512}
            },
            timeout=120
        )
        reply = r.json().get("response", "...").strip()
        if "<think>" in reply:
            reply = reply.split("</think>")[-1].strip()
        # Sirf pehli line lo
        reply = reply.split("\n")[0].strip()
        return reply
    except Exception as e:
        return "Error Sir: " + str(e)[:40]

def send_message(chat_id, text):
    try:
        requests.post(BASE + "/sendMessage",
            json={"chat_id": chat_id, "text": text}, timeout=10)
    except:
        pass

print("Ultron Online!")
while True:
    try:
        r = requests.get(BASE + "/getUpdates",
            params={"offset": offset, "timeout": 10}, timeout=15)
        for u in r.json().get("result", []):
            offset = u["update_id"] + 1
            msg = u.get("message", {})
            text = msg.get("text", "")
            chat_id = msg.get("chat", {}).get("id")
            if text and chat_id:
                print("Sir: " + text)
                reply = get_ai_reply(text)
                send_message(chat_id, reply)
                print("Ultron: " + reply[:60])
    except Exception as e:
        print("Err: " + str(e))
        time.sleep(2)
