import telebot
import requests

BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"
bot = telebot.TeleBot(BOT_TOKEN)

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "qwen2.5:0.5b"

def ask_ai(prompt):
    res = requests.post(OLLAMA_URL, json={
        "model": MODEL,
        "prompt": prompt,
        "stream": False
    })
    return res.json().get("response", "Error")

@bot.message_handler(commands=["start"])
def start(msg):
    bot.reply_to(msg, "Assalamu Alaikum! I am your EDITH AI Bot.\nBuilt by SprizenTech\n\nCommands:\n/ai <question> — Ask AI\n/help — Help")

@bot.message_handler(commands=["help"])
def help(msg):
    bot.reply_to(msg, "EDITH Bot — Starter Package\n\n/ai <your question> — Ask AI\n/start — Welcome message\n\nPowered by SprizenTech")

@bot.message_handler(commands=["ai"])
def ai_reply(msg):
    prompt = msg.text.replace("/ai", "").strip()
    if not prompt:
        bot.reply_to(msg, "Kuch pucho bhai! Example: /ai what is python?")
        return
    bot.reply_to(msg, "Thinking...")
    reply = ask_ai(prompt)
    bot.reply_to(msg, reply)

bot.polling()
