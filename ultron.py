import requests, time, json, os
from datetime import datetime

TOKEN = "8648984508:AAHnzjtLF5NyBHKPGarlkJJosSUoMW4CjWk"
BASE = f"https://api.telegram.org/bot{TOKEN}"

DATA_DIR = "/sdcard/sprizen/memory"
os.makedirs(DATA_DIR, exist_ok=True)

NOTES_FILE = f"{DATA_DIR}/notes.json"
TASKS_FILE = f"{DATA_DIR}/tasks.json"
ORDERS_FILE = f"{DATA_DIR}/orders.json"
PAYMENTS_FILE = f"{DATA_DIR}/payments.json"

PROFILE = {
    "name": "Zaid Khan",
    "standard": "10th Pass",
    "goal": "AI Manager & Entrepreneur",
    "emails": ["khanzaidkhan2626@gmail.com", "pathanzaidkhan2958@gmail.com"],
    "fiverr": "sprizentech",
    "bots": ["@Ultron_Sprizen_bot", "@Sprizentech_bot"],
    "location": "India"
}

def load(file):
    if os.path.exists(file):
        with open(file) as f: return json.load(f)
    return []

def save(file, data):
    with open(file, "w") as f: json.dump(data, f, indent=2)

SYSTEM = f"""You are Ultron, personal AI secretary of {PROFILE['name']}.
Owner info:
- Name: {PROFILE['name']}
- Standard: {PROFILE['standard']}
- Goal: {PROFILE['goal']}
- Email 1: {PROFILE['emails'][0]}
- Email 2: {PROFILE['emails'][1]}
- Fiverr: {PROFILE['fiverr']}
You are sharp, loyal, and highly intelligent.
Reply in Hinglish. Be concise and smart.
Address owner as 'Sir' or 'Zaid Sir'."""

def get_ai_reply(text):
    try:
        r = requests.post("http://127.0.0.1:11434/api/generate",
            json={"model": "qwen2.5:0.5b",
                  "prompt": "/no_think\n" + SYSTEM + "\nSir: " + text + "\nUltron:",
                  "stream": False,
                  "options": {"num_predict": 80, "num_ctx": 512}},
            timeout=120)
        reply = r.json().get("response", "...").strip()
        if "<think>" in reply:
            reply = reply.split("</think>")[-1].strip()
        return reply.split("\n")[0].strip()
    except Exception as e:
        return "Error Sir: " + str(e)[:40]

def send(chat_id, text):
    try:
        requests.post(BASE + "/sendMessage",
            json={"chat_id": chat_id, "text": text}, timeout=10)
    except: pass

def is_save_request(text):
    keywords = ["save karo", "save kar", "yeh save", "note kar", "note karo",
                "yaad kar", "yaad rakh", "likh lo", "likh le", "save it",
                "save this", "remember this"]
    t = text.lower()
    return any(k in t for k in keywords)

def handle(chat_id, text):
    t = text.strip()
    now = datetime.now().strftime("%d-%m-%Y %H:%M")

    # Auto save detection
    if is_save_request(t):
        # Remove save keywords to get actual content
        content = t
        for kw in ["save karo", "save kar", "yeh save", "note kar", "note karo",
                   "yaad kar", "yaad rakh", "likh lo", "likh le", "save it",
                   "save this", "remember this", "yeh", "ye", "ko", "bhi"]:
            content = content.lower().replace(kw, "").strip()
        if not content:
            content = t
        notes = load(NOTES_FILE)
        notes.append({"id": len(notes)+1, "note": content, "time": now})
        save(NOTES_FILE, notes)
        return f"✅ Save ho gaya Sir! Note #{len(notes)}: {content}"

    if t == "/start":
        return f"""⚡ ULTRON ONLINE ⚡
Aapka Personal AI Secretary!

Owner: {PROFILE['name']}
Goal: {PROFILE['goal']}

Commands:
/note <text> - Note save karo
/notes - Sab notes dekho
/task <text> - Task add karo
/tasks - Task list dekho
/donetask <num> - Task complete karo
/order <client> | <project> | <amount> - Order add
/orders - Orders dekho
/paid <num> - Payment mark karo
/payments - Payment history
/profile - Apni info dekho
/ai <sawaal> - AI se baat karo
/status - Aaj ka summary

Ya seedha kuch bhi likho — main samjhunga! 🔥"""

    elif t == "/profile":
        return f"""👤 PROFILE - {PROFILE['name']}

🎓 Standard: {PROFILE['standard']}
🎯 Goal: {PROFILE['goal']}
📧 Email 1: {PROFILE['emails'][0]}
📧 Email 2: {PROFILE['emails'][1]}
💼 Fiverr: {PROFILE['fiverr']}
🤖 Bots: {', '.join(PROFILE['bots'])}
🌍 Location: {PROFILE['location']}

Aap bahut aage jaoge Sir! 🚀"""

    elif t.startswith("/note "):
        content = t[6:].strip()
        notes = load(NOTES_FILE)
        notes.append({"id": len(notes)+1, "note": content, "time": now})
        save(NOTES_FILE, notes)
        return f"✅ Note #{len(notes)} save ho gaya Sir!"

    elif t == "/notes":
        notes = load(NOTES_FILE)
        if not notes: return "📝 Koi note nahi hai abhi."
        result = "📝 NOTES:\n\n"
        for n in notes[-10:]:
            result += f"#{n['id']} [{n['time']}]\n{n['note']}\n\n"
        return result

    elif t.startswith("/task "):
        content = t[6:].strip()
        tasks = load(TASKS_FILE)
        tasks.append({"id": len(tasks)+1, "task": content, "done": False, "time": now})
        save(TASKS_FILE, tasks)
        return f"✅ Task #{len(tasks)} add ho gaya Sir!"

    elif t == "/tasks":
        tasks = load(TASKS_FILE)
        if not tasks: return "📋 Koi task nahi hai."
        result = "📋 TASKS:\n\n"
        for task in tasks:
            status = "✅" if task["done"] else "⏳"
            result += f"{status} #{task['id']}: {task['task']}\n"
        return result

    elif t.startswith("/donetask "):
        try:
            num = int(t.split()[1])
            tasks = load(TASKS_FILE)
            for task in tasks:
                if task["id"] == num:
                    task["done"] = True
                    save(TASKS_FILE, tasks)
                    return f"✅ Task #{num} complete! Shabaash Sir! 🔥"
            return "Task nahi mila Sir."
        except: return "Format: /donetask <number>"

    elif t.startswith("/order "):
        try:
            parts = t[7:].split("|")
            client = parts[0].strip()
            project = parts[1].strip()
            amount = parts[2].strip()
            orders = load(ORDERS_FILE)
            orders.append({"id": len(orders)+1, "client": client,
                          "project": project, "amount": amount,
                          "paid": False, "time": now})
            save(ORDERS_FILE, orders)
            return f"💼 Order #{len(orders)} add!\nClient: {client}\nProject: {project}\nAmount: ₹{amount}\n\nDilvao aur paisa lo Sir! 💪"
        except: return "Format: /order ClientName | Project | Amount"

    elif t.startswith("/sendmenu "):
        target_id = t.split()[1]
        pdf_path = "/sdcard/sprizen/outputs/SprizenTech_Menu.pdf"
        url = f"{BASE}/sendDocument"
        with open(pdf_path, "rb") as f:
            requests.post(url, data={"chat_id": target_id, "caption": "SprizenTech Package Menu - Choose your plan!"}, files={"document": f})
        return "Menu PDF sent Sir!"
    elif t.startswith("/neworder "):
        parts = t.split()
        if len(parts) < 4: return "Format: /neworder <chat_id> <package> <client_name>"
        orders = load(ORDERS_FILE)
        new_order = {"id": len(orders)+1, "client": parts[3], "chat_id": parts[1], "project": parts[2], "amount": "0", "paid": False}
        orders.append(new_order)
        save(ORDERS_FILE, orders)
        return f"Order saved! ID:{len(orders)} | {parts[3]} | {parts[2]}"
    elif t.startswith("/delivered "):
        order_id = int(t.split()[1])
        orders = load(ORDERS_FILE)
        order = next((o for o in orders if o["id"] == order_id), None)
        if not order: return "Order nahi mila Sir."
        pkg = order["project"].upper()
        zip_map = {"EDITH": "EDITH_Package.zip", "JARVIS": "JARVIS_Package.zip", "CUSTOM": "CUSTOM_Package.zip"}
        zip_file = f"/sdcard/sprizen/packages/{zip_map.get(pkg, "")}"
        url = f"{BASE}/sendDocument"
        with open(zip_file, "rb") as f:
            requests.post(url, data={"chat_id": order["chat_id"], "caption": f"Your {pkg} Package is ready! - SprizenTech"}, files={"document": f})
        return f"Delivered {pkg} to {order["client"]} Sir!"
    elif t == "/orders":
        orders = load(ORDERS_FILE)
        if not orders: return "💼 Koi order nahi hai abhi.\nFiverr pe promote karo Sir!"
        result = "💼 ORDERS:\n\n"
        for o in orders:
            paid = "✅ Paid" if o["paid"] else "⏳ Pending"
            result += f"#{o['id']} {paid}\n👤 {o['client']}\n📁 {o['project']}\n💰 ₹{o['amount']}\n\n"
        return result

    elif t.startswith("/paid "):
        try:
            num = int(t.split()[1])
            orders = load(ORDERS_FILE)
            payments = load(PAYMENTS_FILE)
            for o in orders:
                if o["id"] == num:
                    o["paid"] = True
                    payments.append({"order_id": num, "client": o["client"],
                                    "amount": o["amount"], "time": now})
                    save(ORDERS_FILE, orders)
                    save(PAYMENTS_FILE, payments)
                    return f"💰 Payment received!\n👤 {o['client']}\n✅ ₹{o['amount']}\n\nAlla ne barkat di Sir! 🤲"
            return "Order nahi mila Sir."
        except: return "Format: /paid <order_number>"

    elif t == "/payments":
        payments = load(PAYMENTS_FILE)
        if not payments: return "💰 Abhi koi payment nahi.\nKaam karo Sir, paisa aayega! 💪"
        total = 0
        result = "💰 PAYMENTS:\n\n"
        for p in payments:
            result += f"#{p['order_id']} {p['client']}: ₹{p['amount']}\n📅 {p['time']}\n\n"
            try: total += float(p["amount"])
            except: pass
        result += f"📊 Total Earned: ₹{total} 🔥"
        return result

    elif t == "/status":
        tasks = load(TASKS_FILE)
        orders = load(ORDERS_FILE)
        payments = load(PAYMENTS_FILE)
        notes = load(NOTES_FILE)
        pending_tasks = len([x for x in tasks if not x["done"]])
        pending_orders = len([x for x in orders if not x["paid"]])
        total = 0
        for p in payments:
            try: total += float(p["amount"])
            except: pass
        return f"""⚡ ULTRON STATUS
📅 {now}
👤 {PROFILE['name']}

📝 Notes: {len(notes)}
📋 Tasks: {len(tasks)} total | {pending_tasks} pending
💼 Orders: {len(orders)} total | {pending_orders} unpaid
💰 Total Earned: ₹{total}

{('Kuch pending hai Sir, jaldi karo! ⚡' if pending_tasks > 0 or pending_orders > 0 else 'Sab clear hai Sir! 🔥')}"""

    elif t.startswith("/ai "):
        query = t[4:].strip()
        reply = get_ai_reply(query)
        return f"🤖 {reply}"

    else:
        reply = get_ai_reply(t)
        return f"⚡ {reply}"

print(f"⚡ ULTRON ONLINE! Ready to serve {PROFILE['name']} Sir!")
offset = 0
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
                print(f"Sir: {text}")
                reply = handle(chat_id, text)
                send(chat_id, reply)
                print(f"Ultron: {reply[:60]}")
    except Exception as e:
        print("Err: " + str(e))
        time.sleep(2)
