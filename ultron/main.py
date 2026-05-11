#!/usr/bin/env python3
"""
Ultron :: AI Secretary of Zaid Khan - SprizenTech (Permanent Core Path Fix)
"""
from __future__ import annotations
import os
import sys
import json
import time
import asyncio
import logging
from datetime import datetime

# Bulletproof path injection to guarantee 'core' module resolution
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.abspath(os.path.join(CURRENT_DIR, ".."))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

import httpx
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command, CommandStart
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

# Imports will now resolve perfectly
from core.router import SmartRouter, Intent
from core.dispatcher import AdvancedOllamaDispatcher
from core.builder import AutonomousBuilder

# =========== CONFIG ===========
TOKEN = "8648984508:AAHnzjtLF5NyBHKPGarlkJJosSUoMW4CjWk"
OWNER = "7542805090"
DIR = BASE_DIR

PROFILE = {
    "name": "Zaid Khan",
    "business": "SprizenTech",
    "email": "khanzaidkhan2626@gmail.com",
    "fiverr": "fiverr.com/s/8zLp",
    "github": "github.com/Sprizen-ai-system",
}

logging.basicConfig(level=logging.INFO, format="%(asctime)s - [ULTRON] - %(levelname)s - %(message)s")
logger = logging.getLogger("Ultron")

bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.MARKDOWN))
dp = Dispatcher()

router = SmartRouter()
dispatcher = AdvancedOllamaDispatcher(base_url="http://127.0.0.1:11434")
builder = AutonomousBuilder()

def load_json(path: str) -> list | dict:
    try:
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as f: return json.load(f)
    except Exception: pass
    return []

def save_json(path: str, data: list | dict):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    try:
        with open(path, "w", encoding="utf-8") as f: json.dump(data, f, indent=2, ensure_ascii=False)
    except Exception: pass

def load_mem() -> dict:
    res = load_json(f"{DIR}/memory/ultron_memory.json")
    if isinstance(res, dict) and "conversations" in res: return res
    return {"conversations": []}

def save_mem(m: dict):
    save_json(f"{DIR}/memory/ultron_memory.json", m)

def remember(user_txt: str, bot_txt: str):
    m = load_mem()
    m["conversations"].append({"time": str(datetime.now()), "user": user_txt, "bot": bot_txt})
    m["conversations"] = m["conversations"][-50:]
    save_mem(m)

def get_context() -> str:
    m = load_mem()
    convos = m["conversations"][-5:]
    if not convos: return ""
    return "Recent:\n" + "\n".join([f"Zaid: {c['user']}\nUltron: {c['bot']}" for c in convos]) + "\n"

async def smart_reply(text: str) -> str:
    decision = router.route(text)
    ctx = get_context()
    system = (
        f"You are Ultron, Marvel-inspired AI secretary of Zaid Khan.\n"
        f"Owner: Zaid Khan | Business: SprizenTech | Fiverr: fiverr.com/s/8zLp\n"
        f"Always address as 'Sir'. Be sharp, direct, powerful.\n{ctx}"
    )
    full_prompt = f"{system}\nSir said: {text}\nUltron:"
    
    intent_val = getattr(decision.intent, 'value', str(decision.intent))
    model_name = "ducquoc/gemma4-fast-sonnet:latest" if intent_val == "reason" else "deepseek-coder:6.7b"
    
    try:
        res = await dispatcher.generate_async(model=model_name, prompt=full_prompt)
        if isinstance(res, list) and res: return str(res[0])
        return str(res)
    except Exception as e:
        logger.error(f"Ollama error: {e}")
        return f"Ollama offline Sir! Make sure daemon is fully loaded. ({e})"

@dp.message.outer_middleware()
async def security_middleware(handler, event: types.Message, data: dict):
    if str(event.from_user.id) != OWNER:
        await event.answer("⚠️ Unauthorized access!")
        return
    return await handler(event, data)

@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    await message.answer(f"⚡ ULTRON ONLINE — {PROFILE['name']} Sir!")

@dp.message(Command("status"))
async def cmd_status(message: types.Message):
    now_str = datetime.now().strftime("%d/%m %H:%M")
    notes = load_json(f"{DIR}/memory/notes.json")
    tasks = load_json(f"{DIR}/memory/tasks.json")
    orders = load_json(f"{DIR}/memory/orders.json")
    mem = load_mem()
    
    pending = len([x for x in tasks if isinstance(x, dict) and not x.get("done")])
    unpaid = len([x for x in orders if isinstance(x, dict) and not x.get("paid")])
    alert = "⚠️ Action needed Sir!" if (pending or unpaid) else "✅ All clear Sir!"
    
    status_txt = (
        f"⚡ *ULTRON STATUS* ({now_str})\n👤 {PROFILE['name']}\n"
        f"📝 Notes: {len(notes)} | 📌 Tasks: {pending} pending\n"
        f"📦 Orders: {unpaid} unpaid\n🧠 Memory: {len(mem.get('conversations', []))} convos\n\n_{alert}_"
    )
    await message.answer(status_txt)

@dp.message(Command("code"))
async def cmd_code(message: types.Message):
    query = message.text.replace("/code", "", 1).strip()
    if not query:
        await message.answer("Format: /code <query>")
        return
    msg = await message.answer("💻 Coding & Building...")
    reply = await smart_reply(f"Write Python code: {query}")
    path, res = builder.build_and_run(reply)
    
    out = f"⚡ *CODE RESPONSE:*\n{reply[:2000]}\n\n"
    if path:
        out += f"💾 Saved: `{path}`\n⚙️ Success: {res.success}\n"
        if res.output: out += f"📤 Output:\n```\n{res.output}\n```"
        if res.error: out += f"❌ Error:\n```\n{res.error}\n```"
    await msg.edit_text(out)

@dp.message()
async def general_chat(message: types.Message):
    txt = message.text.strip()
    if txt.startswith("/"): return
    msg = await message.answer("⚡ Processing...")
    reply = await smart_reply(txt)
    remember(txt, reply)
    await msg.edit_text(reply)

async def main():
    print(f"⚡ ULTRON ONLINE — {PROFILE['name']} Sir!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    try: asyncio.run(main())
    except (KeyboardInterrupt, SystemExit): pass
