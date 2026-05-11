#!/usr/bin/env python3
"""
Ultron :: AI Secretary of Zaid Khan - SprizenTech (Async Upgrade)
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

from core.router import SmartRouter, Intent
from core.dispatcher import AdvancedOllamaDispatcher
from core.builder import AutonomousBuilder

# =========== CONFIG ===========
TOKEN = "8648984508:AAHnzjtLF5NyBHKPGarlkJJosSUoMW4CjWk"
OWNER = "7542805090"
PC_API = "https://gizzard-ferret-subsidize.ngrok-free.dev"
DIR = "/sdcard/sprizen"

PROFILE = {
    "name": "Zaid Khan",
    "business": "SprizenTech",
    "email": "khanzaidkhan2626@gmail.com",
    "fiverr": "fiverr.com/s/8zLp",
    "github": "github.com/Sprizen-ai-system",
}

# Logging setup
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger("Ultron")

# =========== INIT ===========
bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.MARKDOWN))
dp = Dispatcher()

router = SmartRouter()
dispatcher = AdvancedOllamaDispatcher()
builder = AutonomousBuilder()

# =========== MEMORY ===========
def load_json(path: str) -> list | dict:
    try:
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
    except Exception as e:
        logger.error(f"Error loading JSON {path}: {e}")
    return []

def save_json(path: str, data: list | dict):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    except Exception as e:
        logger.error(f"Error saving JSON {path}: {e}")

def load_mem() -> dict:
    res = load_json(f"{DIR}/memory/ultron_memory.json")
    if isinstance(res, dict) and "conversations" in res:
        return res
    return {"conversations": []}

def save_mem(m: dict):
    save_json(f"{DIR}/memory/ultron_memory.json", m)

def remember(user_txt: str, bot_txt: str):
    m = load_mem()
    m["conversations"].append({
        "time": str(datetime.now()),
        "user": user_txt,
        "bot": bot_txt
    })
    m["conversations"] = m["conversations"][-50:]
    save_mem(m)

def get_context() -> str:
    m = load_mem()
    convos = m["conversations"][-5:]
    if not convos:
        return ""
    ctx = "Recent:\n"
    for c in convos:
        ctx += f"Zaid: {c['user']}\nUltron: {c['bot']}\n"
    return ctx

# =========== AI ENGINE ===========
async def ask_pc(prompt: str) -> str:
    """Async request directly to PC ngrok URL"""
    try:
        async with httpx.AsyncClient(timeout=120.0) as client:
            r = await client.post(
                f"{PC_API}/api/generate",
                json={"model": "ducquoc/gemma4-fast-sonnet:latest", "prompt": prompt, "stream": False}
            )
            if r.status_code == 200:
                return r.json().get("response", "").strip()
    except Exception as e:
        logger.warning(f"PC connection failed: {e}")
    return ""

async def smart_reply(text: str) -> str:
    decision = router.route(text)
    ctx = get_context()
    
    system = (
        f"You are Ultron, Marvel-inspired AI secretary of Zaid Khan.\n"
        f"Owner: Zaid Khan | Business: SprizenTech | Fiverr: fiverr.com/s/8zLp\n"
        f"Always address as 'Sir'. Be sharp, direct, powerful.\n{ctx}"
    )
    
    full_prompt = f"{system}\nSir said: {text}\nUltron:"
    
    # Try PC first for heavy tasks or code logic
    # Make sure to handle enum correctly depending on slot implementation
    intent_val = getattr(decision.intent, 'value', str(decision.intent))
    if intent_val == "code" or len(text) > 100:
        reply = await ask_pc(full_prompt)
        if reply:
            return reply
            
    # Fallback to local phone dispatcher async
    try:
        res = await dispatcher.generate_async(
            model="ducquoc/gemma4-fast-sonnet:latest" if intent_val == "reason" else "deepseek-coder:6.7b",
            prompt=full_prompt
        )
        if isinstance(res, str):
            return res
        elif isinstance(res, list) and res:
            return res[0]
    except Exception as e:
        logger.error(f"Ollama offline or error: {e}")
        return "Ollama offline Sir! Start with: ollama serve"
    return "Error processing response."

# =========== MIDDLEWARE / SECURITY ===========
@dp.message.outer_middleware()
async def security_middleware(handler, event: types.Message, data: dict):
    """Rejects anyone who is not Zaid Khan"""
    if str(event.from_user.id) != OWNER:
        await event.answer("⚠️ Unauthorized access!")
        return
    return await handler(event, data)

# =========== HANDLERS ===========

@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    await message.answer(f"⚡ ULTRON ONLINE — {PROFILE['name']} Sir!")

@dp.message(Command("help"))
async def cmd_help(message: types.Message):
    help_text = (
        "⚡ *ULTRON COMMANDS:*\n"
        "/ai <query> — Smart AI\n"
        "/code <query> — Generate & run code\n"
        "/pc <query> — PC model direct\n"
        "/note <text> — Add Note\n"
        "/notes — View Notes\n"
        "/task <text> — Add Task\n"
        "/tasks — View Tasks\n"
        "/done <number> — Complete Task\n"
        "/neworder <chat_id> <package> <name> — Add Order\n"
        "/orders — View Orders\n"
        "/sendmenu — Send PDF Menu\n"
        "/delivered <id> — Send Package ZIP\n"
        "/paid <id> — Mark Order Paid\n"
        "/status — Full Dashboard Status"
    )
    await message.answer(help_text)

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
        f"⚡ *ULTRON STATUS* ({now_str})\n"
        f"👤 {PROFILE['name']}\n"
        f"📝 Notes: {len(notes)} | 📌 Tasks: {pending} pending\n"
        f"📦 Orders: {unpaid} unpaid\n"
        f"🧠 Memory: {len(mem.get('conversations', []))} convos\n\n"
        f"_{alert}_"
    )
    await message.answer(status_txt)

@dp.message(Command("ai"))
async def cmd_ai(message: types.Message):
    query = message.text.replace("/ai", "", 1).strip()
    if not query:
        await message.answer("Format: /ai <query>")
        return
    msg = await message.answer("⚡ Processing...")
    reply = await smart_reply(query)
    remember(query, reply)
    await msg.edit_text(reply)

@dp.message(Command("code"))
async def cmd_code(message: types.Message):
    query = message.text.replace("/code", "", 1).strip()
    if not query:
        await message.answer("Format: /code <query>")
        return
    msg = await message.answer("💻 Coding & Building...")
    reply = await smart_reply(f"Write Python code: {query}")
    
    # Run the extracted code via AutonomousBuilder
    path, res = builder.build_and_run(reply)
    
    out = f"⚡ *CODE RESPONSE:*\n{reply[:2000]}\n\n"
    if path:
        out += f"💾 Saved: `{path}`\n"
        out += f"⚙️ Success: {res.success}\n"
        if res.output:
            out += f"📤 Output:\n```\n{res.output}\n```"
        if res.error:
            out += f"❌ Error:\n```\n{res.error}\n```"
    await msg.edit_text(out)

@dp.message(Command("pc"))
async def cmd_pc(message: types.Message):
    query = message.text.replace("/pc", "", 1).strip()
    if not query:
        await message.answer("Format: /pc <query>")
        return
    msg = await message.answer("🖥️ Hitting PC Model directly...")
    reply = await ask_pc(query)
    if reply:
        await msg.edit_text(f"🖥️ *PC:* {reply}")
    else:
        await msg.edit_text("⚠️ PC offline Sir!")

@dp.message(Command("note"))
async def cmd_note(message: types.Message):
    txt = message.text.replace("/note", "", 1).strip()
    if not txt:
        await message.answer("Format: /note <text>")
        return
    notes = load_json(f"{DIR}/memory/notes.json")
    if not isinstance(notes, list): notes = []
    notes.append(txt)
    save_json(f"{DIR}/memory/notes.json", notes)
    await message.answer("📝 Note saved Sir!")

@dp.message(Command("notes"))
async def cmd_notes(message: types.Message):
    notes = load_json(f"{DIR}/memory/notes.json")
    if not notes or not isinstance(notes, list):
        await message.answer("📝 No notes Sir!")
        return
    out = "📝 *NOTES:*\n" + "\n".join([f"{i+1}. {n}" for i, n in enumerate(notes[-10:])])
    await message.answer(out)

@dp.message(Command("task"))
async def cmd_task(message: types.Message):
    txt = message.text.replace("/task", "", 1).strip()
    if not txt:
        await message.answer("Format: /task <text>")
        return
    tasks = load_json(f"{DIR}/memory/tasks.json")
    if not isinstance(tasks, list): tasks = []
    tasks.append({"task": txt, "done": False, "time": datetime.now().strftime("%d/%m %H:%M")})
    save_json(f"{DIR}/memory/tasks.json", tasks)
    await message.answer("📌 Task added Sir!")

@dp.message(Command("tasks"))
async def cmd_tasks(message: types.Message):
    tasks = load_json(f"{DIR}/memory/tasks.json")
    if not tasks or not isinstance(tasks, list):
        await message.answer("✅ No tasks Sir!")
        return
    out = "📌 *TASKS:*\n"
    for i, t in enumerate(tasks):
        if isinstance(t, dict):
            status = "✅" if t.get("done") else "⏳"
            out += f"{i+1}. {status} {t.get('task')}\n"
    await message.answer(out)

@dp.message(Command("done"))
async def cmd_done(message: types.Message):
    try:
        idx = int(message.text.split()[1]) - 1
        tasks = load_json(f"{DIR}/memory/tasks.json")
        if isinstance(tasks, list) and 0 <= idx < len(tasks) and isinstance(tasks[idx], dict):
            tasks[idx]["done"] = True
            save_json(f"{DIR}/memory/tasks.json", tasks)
            await message.answer(f"✅ Task {idx+1} done Sir!")
        else:
            await message.answer("⚠️ Invalid task number.")
    except Exception:
        await message.answer("Format: /done <number>")

@dp.message(Command("neworder"))
async def cmd_neworder(message: types.Message):
    parts = message.text.split()
    if len(parts) < 4:
        await message.answer("Format: /neworder <chat_id> <package> <name>")
        return
    orders = load_json(f"{DIR}/memory/orders.json")
    if not isinstance(orders, list): orders = []
    
    order_id = len(orders) + 1
    order = {
        "id": order_id,
        "chat_id": parts[1],
        "project": parts[2].upper(),
        "client": " ".join(parts[3:]),
        "amount": "0",
        "paid": False,
        "time": datetime.now().strftime("%d/%m %H:%M")
    }
    orders.append(order)
    save_json(f"{DIR}/memory/orders.json", orders)
    await message.answer(f"📦 Order #{order_id} | {order['client']} | {order['project']} added Sir!")

@dp.message(Command("orders"))
async def cmd_orders(message: types.Message):
    orders = load_json(f"{DIR}/memory/orders.json")
    if not orders or not isinstance(orders, list):
        await message.answer("📦 No orders Sir!")
        return
    out = "📦 *ORDERS:*\n"
    for o in orders:
        if isinstance(o, dict):
            st = "✅" if o.get("paid") else "⏳"
            out += f"#{o.get('id')} {st} {o.get('client')} | {o.get('project')}\n"
    await message.answer(out)

@dp.message(Command("sendmenu"))
async def cmd_sendmenu(message: types.Message):
    path = f"{DIR}/outputs/SprizenTech_Menu.pdf"
    if not os.path.exists(path):
        await message.answer("⚠️ Menu PDF not found!")
        return
    await message.answer_document(types.FSInputFile(path), caption="📋 SprizenTech Packages Menu Sir!")

@dp.message(Command("delivered"))
async def cmd_delivered(message: types.Message):
    try:
        oid = int(message.text.split()[1])
        orders = load_json(f"{DIR}/memory/orders.json")
        order = next((o for o in orders if isinstance(o, dict) and o.get("id") == oid), None)
        
        if not order:
            await message.answer("⚠️ Order not found Sir!")
            return
            
        pkg = str(order.get("project", "")).upper()
        zmap = {
            "EDITH": "EDITH_Package.zip",
            "JARVIS": "JARVIS_Package.zip",
            "CUSTOM": "CUSTOM_Package.zip"
        }
        filename = zmap.get(pkg)
        if not filename:
            await message.answer(f"⚠️ Package mapping unknown for: {pkg}")
            return
            
        zip_path = f"{DIR}/packages/{filename}"
        if not os.path.exists(zip_path):
            await message.answer(f"⚠️ ZIP file missing: {zip_path}")
            return
            
        # Deliver via bot directly to the client chat ID saved in order
        target_chat = order.get("chat_id")
        await bot.send_document(
            chat_id=target_chat,
            document=types.FSInputFile(zip_path),
            caption=f"🚀 {pkg} Package Delivered. Thank you for choosing SprizenTech!"
        )
        await message.answer(f"🚀 {pkg} delivered to {order.get('client')} Sir!")
    except Exception as e:
        await message.answer(f"Format: /delivered <order_id> | Error: {e}")

@dp.message(Command("paid"))
async def cmd_paid(message: types.Message):
    try:
        oid = int(message.text.split()[1])
        orders = load_json(f"{DIR}/memory/orders.json")
        payments = load_json(f"{DIR}/memory/payments.json")
        if not isinstance(payments, list): payments = []
        
        found = False
        for o in orders:
            if isinstance(o, dict) and o.get("id") == oid:
                o["paid"] = True
                payments.append({
                    "order_id": oid, 
                    "client": o.get("client"), 
                    "time": datetime.now().strftime("%d/%m %H:%M")
                })
                found = True
                break
                
        if found:
            save_json(f"{DIR}/memory/orders.json", orders)
            save_json(f"{DIR}/memory/payments.json", payments)
            await message.answer(f"💰 Payment confirmed #{oid} Sir! Allah ne barkat di! 🤲")
        else:
            await message.answer("⚠️ Order not found Sir!")
    except Exception:
        await message.answer("Format: /paid <order_id>")

@dp.message()
async def general_chat(message: types.Message):
    """Handles standard messaging to AI"""
    txt = message.text.strip()
    if txt.startswith("/"): 
        return # Ignore wrong slash commands
        
    msg = await message.answer("⚡ Processing...")
    reply = await smart_reply(txt)
    remember(txt, reply)
    await msg.edit_text(reply)

# =========== START ===========
async def main():
    print(f"⚡ ULTRON ONLINE — {PROFILE['name']} Sir!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        print("Ultron stopped.")

