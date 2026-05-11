#!/usr/bin/env python3
"""
SprizenTech :: Client-Facing Sales AI Bot (Async + Inline Buttons Upgrade)
"""
from __future__ import annotations
import os
import sys
import json
import time
import asyncio
import logging
from datetime import datetime

# Adjust path for core imports
sys.path.insert(0, "/sdcard/sprizen")

import httpx
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command, CommandStart
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.utils.keyboard import InlineKeyboardBuilder

from core.router import SmartRouter, Intent
from core.dispatcher import AdvancedOllamaDispatcher

# =========== CONFIG ===========
TOKEN = "8685846512:AAHC2SPHGfDpAzV_KztqSNar3Y8Witb9A50"
OWNER_ID = "7542805090"
PC_API = "https://gizzard-ferret-subsidize.ngrok-free.dev"
DIR = "/sdcard/sprizen"

logging.basicConfig(level=logging.INFO, format="%(asctime)s - [CLIENT BOT] - %(levelname)s - %(message)s")
logger = logging.getLogger("SprizenClient")

# =========== INIT ===========
bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.MARKDOWN))
dp = Dispatcher()

router = SmartRouter()
dispatcher = AdvancedOllamaDispatcher()

# =========== MEMORY (Chat History) ===========
def load_json(path: str) -> dict:
    try:
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
    except Exception as e:
        logger.error(f"Error loading JSON {path}: {e}")
    return {}

def save_json(path: str, data: dict):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    except Exception as e:
        logger.error(f"Error saving JSON {path}: {e}")

def get_history(chat_id: int | str) -> list:
    chats = load_json(f"{DIR}/memory/chats.json")
    return chats.get(str(chat_id), [])[-5:]

def save_history(chat_id: int | str, user_txt: str, bot_txt: str):
    chats = load_json(f"{DIR}/memory/chats.json")
    cid = str(chat_id)
    if cid not in chats:
        chats[cid] = []
    chats[cid].append({
        "time": datetime.now().strftime("%d/%m %H:%M"),
        "user": user_txt,
        "bot": bot_txt
    })
    chats[cid] = chats[cid][-50:] # Keep last 50
    save_json(f"{DIR}/memory/chats.json", chats)

# =========== AI ENGINE ===========
async def ask_pc(prompt: str) -> str:
    try:
        async with httpx.AsyncClient(timeout=120.0) as client:
            r = await client.post(
                f"{PC_API}/api/generate",
                json={"model": "ducquoc/gemma4-fast-sonnet:latest", "prompt": prompt, "stream": False}
            )
            if r.status_code == 200:
                return r.json().get("response", "").strip()
    except Exception as e:
        logger.warning(f"PC offline: {e}")
    return ""

async def smart_reply(text: str, chat_id: int | str) -> str:
    history = get_history(chat_id)
    ctx = ""
    if history:
        ctx = "Previous:\n" + "\n".join([f"User: {h['user']}\nBot: {h['bot']}" for h in history]) + "\n"

    decision = router.route(text)
    
    system = (
        "You are SprizenTech AI Assistant.\n"
        "SprizenTech builds custom AI bots with local LLMs.\n"
        "Packages: EDITH $90 | JARVIS $150 | CUSTOM $300\n"
        "No monthly fees. Full source code. Lifetime ownership.\n"
        "Fiverr: fiverr.com/s/8zLp\n"
        "Be helpful, professional, convince clients to order.\n"
        f"{ctx}"
    )
    
    full_prompt = f"{system}\nClient: {text}\nSprizenTech AI:"
    
    intent_val = getattr(decision.intent, 'value', str(decision.intent))
    
    # Try PC first for complex logic
    if intent_val == "code" or len(text) > 100:
        reply = await ask_pc(full_prompt)
        if reply:
            save_history(chat_id, text, reply)
            return reply
            
    # Fallback to local dispatcher
    try:
        reply = await dispatcher.generate_async(
            model="ducquoc/gemma4-fast-sonnet:latest",
            prompt=full_prompt
        )
        if isinstance(reply, list): reply = reply[0]
        save_history(chat_id, text, reply)
        return reply
    except Exception:
        return "I am SprizenTech AI! Ask me anything about our AI bots."

# =========== KEYBOARDS BUILDER ===========
def get_main_menu() -> types.InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text="💰 View Packages", callback_data="btn_packages")
    builder.button(text="🤖 Live Demo", callback_data="btn_demo")
    builder.button(text="❓ How it works", callback_data="btn_howitworks")
    builder.button(text="📞 Contact", callback_data="btn_contact")
    builder.adjust(2, 2) # 2 buttons per row
    return builder.as_markup()

def get_packages_menu() -> types.InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text="EDITH – $90", callback_data="pkg_edith")
    builder.button(text="JARVIS – $150", callback_data="pkg_jarvis")
    builder.button(text="CUSTOM – $300", callback_data="pkg_custom")
    builder.button(text="💬 Ask Question", callback_data="btn_ask")
    builder.adjust(1, 1, 1, 1)
    return builder.as_markup()

# =========== HANDLERS ===========

@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    welcome_txt = (
        "🚀 *Welcome to SprizenTech!*\n\n"
        "I build custom AI bots with *local LLMs*.\n"
        "✅ No monthly fees\n"
        "✅ Full source code\n"
        "✅ Lifetime ownership\n\n"
        "What can I help you with?"
    )
    await message.answer(welcome_txt, reply_markup=get_main_menu())

# --- Callback Query Handlers (Button Clicks) ---

@dp.callback_query(F.data == "btn_packages")
async def handle_packages_btn(callback: types.CallbackQuery):
    pdf_path = f"{DIR}/outputs/SprizenTech_Menu.pdf"
    chat_id = callback.message.chat.id
    
    if os.path.exists(pdf_path):
        await bot.send_document(
            chat_id=chat_id,
            document=types.FSInputFile(pdf_path),
            caption="📂 *SprizenTech Packages — Choose your plan!*"
        )
    
    await bot.send_message(
        chat_id=chat_id,
        text="Choose your package below to proceed:",
        reply_markup=get_packages_menu()
    )
    await callback.answer()

@dp.callback_query(F.data.startswith("pkg_"))
async def handle_pkg_selection(callback: types.CallbackQuery):
    pkg_map = {
        "pkg_edith": ("EDITH", "$90"),
        "pkg_jarvis": ("JARVIS", "$150"),
        "pkg_custom": ("CUSTOM", "$300")
    }
    name, price = pkg_map.get(callback.data, ("AI Package", ""))
    
    response_txt = (
        f"✅ *{name} ({price})* – Great choice!\n\n"
        "🔗 *Order on Fiverr:* [fiverr.com/s/8zLp](https://fiverr.com/s/8zLp)\n"
        "▫️ Or message our Founder directly via Contact button!\n\n"
        "🚀 _Delivery starts same day after confirmation!_"
    )
    await callback.message.answer(response_txt, disable_web_page_preview=True)
    await callback.answer()

@dp.callback_query(F.data == "btn_demo")
async def handle_demo_btn(callback: types.CallbackQuery):
    await bot.send_chat_action(chat_id=callback.message.chat.id, action="typing")
    reply = await smart_reply("Show me what you can do as an AI bot", callback.message.chat.id)
    await callback.message.answer(f"🤖 *Live Demo:*\n{reply}")
    await callback.answer()

@dp.callback_query(F.data == "btn_howitworks")
async def handle_how_btn(callback: types.CallbackQuery):
    how_txt = (
        "❓ *How SprizenTech Works:*\n\n"
        "1️⃣ Choose your package\n"
        "2️⃣ I build your custom AI bot\n"
        "3️⃣ Full source code delivered\n"
        "4️⃣ Bot runs securely on your device\n\n"
        "⚡ *Why SprizenTech?*\n"
        "🔒 100% Privacy – local AI\n"
        "💸 Zero API costs forever\n"
        "👑 Full ownership\n"
        "🧠 Powered by latest LLMs"
    )
    await callback.message.answer(how_txt)
    await callback.answer()

@dp.callback_query(F.data == "btn_contact")
async def handle_contact_btn(callback: types.CallbackQuery):
    contact_txt = (
        "📞 *Contact SprizenTech:*\n\n"
        "▫️ *Fiverr:* [fiverr.com/s/8zLp](https://fiverr.com/s/8zLp)\n"
        "▫️ *Telegram:* @Sprizentech_bot\n"
        "▫️ *Email:* khanzaidkhan2626@gmail.com\n\n"
        "⚡ _Response within 1 hour!_"
    )
    await callback.message.answer(contact_txt, disable_web_page_preview=True)
    # Trigger alert to Owner ID directly
    try:
        await bot.send_message(
            chat_id=OWNER_ID, 
            text=f"🔔 *Lead Alert:* Client {callback.from_user.first_name} clicked Contact!"
        )
    except Exception: pass
    await callback.answer()

@dp.callback_query(F.data == "btn_ask")
async def handle_ask_btn(callback: types.CallbackQuery):
    await callback.message.answer("💬 Feel free to type your question below. Our AI will answer instantly!")
    await callback.answer()

# --- Fallback Text Handler ---

@dp.message()
async def handle_client_text(message: types.Message):
    txt = message.text.strip()
    if txt.startswith("/"): return
    
    await bot.send_chat_action(chat_id=message.chat.id, action="typing")
    reply = await smart_reply(txt, message.chat.id)
    await message.answer(f"🤖 {reply}")

# =========== START ===========
async def main():
    print("🚀 SprizenTech Client Bot ONLINE (With Inline Buttons)!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        print("Bot stopped.")
