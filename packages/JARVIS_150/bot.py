import telebot
import requests
import json
import os

BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"
bot = telebot.TeleBot(BOT_TOKEN)

OLLAMA_URL = "http://localhost:11434/api/generate"
NOTES_FILE = "notes.json"

def ask_ai(prompt, model="qwen2.5:0.5b"):
    try:
        res = requests.post(OLLAMA_URL, json={
            "model": model,
            "prompt": prompt,
            "stream": False
        })
        return res.json().get("response", "Error")
    except:
        return "AI offline hai abhi."

def load_notes():
    if os.path.exists(NOTES_FILE):
        return json.load(open(NOTES_FILE))
    return []

def save_notes(notes):
    json.dump(notes, open(NOTES_FILE, "w"))

@bot.message_handler(commands=["start"])
def start(msg):
    bot.reply_to(msg, "JARVIS AI Bot - Smart Package\nBy SprizenTech\n\n/ai - Ask AI\n/note - Save note\n/notes - View notes\n/help - Help")

@bot.message_handler(commands=["ai"])
def ai(msg):
    prompt = msg.text.replace("/ai", "").strip()
    if not prompt:
        bot.reply_to(msg, "Example: /ai what is machine learning?")
        return
    bot.reply_to(msg, "Thinking...")
    reply = ask_ai(prompt, "gemma3:1b")
    bot.reply_to(msg, reply)

@bot.message_handler(commands=["note"])
def note(msg):
    text = msg.text.replace("/note", "").strip()
    if not text:
        bot.reply_to(msg, "Example: /note Meeting at 5pm")
        return
    notes = load_notes()
    notes.append(text)
    save_notes(notes)
    bot.reply_to(msg, "Note saved!")

@bot.message_handler(commands=["notes"])
def notes(msg):
    notes = load_notes()
    if not notes:
        bot.reply_to(msg, "No notes yet.")
        return
    result = "\n".join([f"{i+1}. {n}" for i,n in enumerate(notes)])
    bot.reply_to(msg, result)

@bot.message_handler(func=lambda m: True)
def auto_reply(msg):
    reply = ask_ai(msg.text)
    bot.reply_to(msg, reply)

bot.polling()
