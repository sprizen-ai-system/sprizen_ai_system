#!/usr/bin/env python3
"""
SprizenTech :: Client-Facing Sales AI Bot (Path-Fixed Async Enterprise)
"""
from __future__ import annotations
import os
import sys
import json
import time
import asyncio
import logging
from datetime import datetime

# Absolutely force the correct base path for core module imports
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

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
DIR = BASE_DIR

logging.basicConfig(level=logging.INFO, format="%(asctime)s - [CLIENT BOT] - %(levelname)s - %(message)s")
logger = logging.getLogger("SprizenClient")

bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.MARKDOWN))
dp = Dispatcher()

router = SmartRouter()
dispatcher = AdvancedOllamaDispatcher(base_url="http://127.0.0.1:11434")

def get_history(chat_id: int | str) -> list:
    try:
        path = f"{DIR}/memory/chats.json"
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f).get(str(chat_id), [])[-5:]
    except Exception: pass
    return []

def save_history(chat_id: int | str, user_txt: str, bot_txt: str):
    path = f"{DIR}/memory/chats.json"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    chats = {}
    try:
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as f: chats = json.load(f)
    except Exception: pass
    
    cid = str(chat_id)
    if cid not in chats: chats[cid] = []
    chats[cid].append({"time": datetime.now().strftime("%d/%m %H:%M"), "user": user_txt, "bot": bot_txt})
    chats[cid] = chats[cid][-50:]
    
    try:
        with open(path, "w", encoding="utf-8") as f: json.dump(chats, f, indent=2)
    except Exception: pass

async def smart_reply(text: str, chat_id: int | str) -> str:
    history = get_history(chat_id)
    ctx = ("Previous:\n" + "\n".join([f"User: {h['user']}\nBot: {h['bot']}" for h in history]) + "\n") if history else ""
    
    decision = router.route(text)
    system = (
        "You are SprizenTech AI Assistant.\n"
        "SprizenTech builds custom AI bots with local LLMs.\n"
        "Packages: EDITH $90 | JARVIS $150 | CUSTOM $300\n"
        "Fiverr: fiverr.com/s/8zLp\n"
        "Be helpful, professional, convince clients to order.\n" + ctx
    )
    full_prompt = f"{system}\nClient: {text}\nSprizenTech AI:"
    
    try:
        reply = await dispatcher.generate_async(model="ducquoc/gemma4-fast-sonnet:latest", prompt=full_prompt)
        if isinstance(reply, list) and reply: reply = reply[0]
        save_history(chat_id, text, str(reply))
        return str(reply)
    except Exception:
        return "I am SprizenTech AI! Ask me anything about our AI bots."

def get_main_menu() -> types.InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text="💰 View Packages", callback_data="btn_packages")
    builder.button(text="📞 Contact", callback_data="btn_contact")
    builder.adjust(2)
    return builder.as_markup()

@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    welcome_txt = (
        "🚀 *Welcome to SprizenTech!*\n\n"
        "I build custom AI bots with *local LLMs*.\n"
        "✅ No monthly fees\n✅ Full source code\n✅ Lifetime ownership\n\n"
        "What can I help you with?"
    )
    await message.answer(welcome_txt, reply_markup=get_main_menu())

@dp.callback_query(F.data == "btn_packages")
async def handle_packages_btn(callback: types.CallbackQuery):
    pdf_path = f"{DIR}/outputs/SprizenTech_Menu.pdf"
    if os.path.exists(pdf_path):
        await bot.send_document(chat_id=callback.message.chat.id, document=types.FSInputFile(pdf_path), caption="📂 Choose your plan!")
    else:
        await callback.message.answer("🔗 Visit our Fiverr: [fiverr.com/s/8zLp](https://fiverr.com/s/8zLp)", disable_web_page_preview=True)
    await callback.answer()

@dp.callback_query(F.data == "btn_contact")
async def handle_contact_btn(callback: types.CallbackQuery):
    await callback.message.answer("📞 *Contact:* khanzaidkhan2626@gmail.com | Telegram: @Sprizentech_bot")
    try: await bot.send_message(chat_id=OWNER_ID, text=f"🔔 Lead Alert: {callback.from_user.first_name} clicked Contact!")
    except Exception: pass
    await callback.answer()

@dp.message()
async def handle_client_text(message: types.Message):
    txt = message.text.strip()
    if txt.startswith("/"): return
    await bot.send_chat_action(chat_id=message.chat.id, action="typing")
    reply = await smart_reply(txt, message.chat.id)
    await message.answer(f"🤖 {reply}")

async def main():
    print("🚀 SprizenTech Client Bot ONLINE!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    try: asyncio.run(main())
    except (KeyboardInterrupt, SystemExit): pass
