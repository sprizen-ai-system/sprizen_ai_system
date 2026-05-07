import requests, time, json, os
from datetime import datetime

TOKEN = "8685846512:AAHC2SPHGfDpAzV_KztqSNar3Y8Witb9A50"
BASE = f"https://api.telegram.org/bot{TOKEN}"

DATA_DIR = "/sdcard/sprizen/memory"
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs("/sdcard/sprizen/outputs", exist_ok=True)

CLIENTS_FILE = f"{DATA_DIR}/clients.json"
PROJECTS_FILE = f"{DATA_DIR}/projects.json"
LOGS_FILE = f"{DATA_DIR}/logs.json"

# ===== SMART MODEL ROUTER =====
FAST_MODEL = "qwen2.5:0.5b"
CODE_MODEL = "gemma3:1b"
HEAVY_MODEL = "qwen3:1.7b"

CODE_KEYWORDS = [
    "code", "script", "python", "bug", "error", "fix", "function",
    "class", "import", "def ", "html", "css", "javascript", "js",
    "bot", "api", "json", "database", "sql", "flask", "django",
    "program", "develop", "likh", "banao", "debug", "syntax"
]

HEAVY_KEYWORDS = [
    "analyze", "analysis", "explain", "summarize", "compare",
    "business plan", "strategy", "research", "detailed", "complete",
    "samjhao", "detail", "poora", "full", "architecture",
    "design system", "plan karo", "roadmap", "proposal"
]

def get_model(text):
    t = text.lower()
    for k in HEAVY_KEYWORDS:
        if k in t:
            return HEAVY_MODEL, "🧠 Deep"
    for k in CODE_KEYWORDS:
        if k in t:
            return CODE_MODEL, "💻 Code"
    return FAST_MODEL, "⚡ Fast"

def load(file):
    if os.path.exists(file):
        with open(file) as f: return json.load(f)
    return []

def save(file, data):
    with open(file, "w") as f: json.dump(data, f, indent=2)

SYSTEM_FAST = """You are SprizenTech AI assistant by Zaid Khan.
Be helpful, friendly, concise. Reply in Hinglish."""

SYSTEM_CODE = """You are SprizenTech expert coding assistant by Zaid Khan.
You specialize in Python, Telegram bots, Flask, APIs, and automation.
Give clean working code. Explain briefly. Reply in Hinglish."""

SYSTEM_HEAVY = """You are SprizenTech senior AI analyst by Zaid Khan.
You handle complex analysis, business strategy, detailed explanations.
Be thorough and accurate. Reply in Hinglish."""

def get_system(model):
    if model == CODE_MODEL: return SYSTEM_CODE
    if model == HEAVY_MODEL: return SYSTEM_HEAVY
    return SYSTEM_FAST

def get_ai_reply(text):
    model, mode = get_model(text)
    system = get_system(model)
    try:
        tokens = 150 if model == HEAVY_MODEL else 100
        r = requests.post("http://127.0.0.1:11434/api/generate",
            json={"model": model,
                  "prompt": "/no_think\n" + system + "\nUser: " + text + "\nSprizenTech:",
                  "stream": False,
                  "options": {"num_predict": tokens, "num_ctx": 512}},
            timeout=120)
        reply = r.json().get("response", "...").strip()
        if "<think>" in reply:
            reply = reply.split("</think>")[-1].strip()
        reply = reply.split("\n")[0].strip()
        return reply, mode
    except Exception as e:
        return "Error: " + str(e)[:40], mode

def send(chat_id, text):
    try:
        requests.post(BASE + "/sendMessage",
            json={"chat_id": chat_id, "text": text}, timeout=10)
    except: pass

def log_request(user, text, model, reply):
    logs = load(LOGS_FILE)
    logs.append({
        "user": user,
        "query": text[:100],
        "model": model,
        "reply": reply[:100],
        "time": datetime.now().strftime("%d-%m-%Y %H:%M")
    })
    if len(logs) > 200: logs = logs[-200:]
    save(LOGS_FILE, logs)

def handle(chat_id, user, text):
    t = text.strip()
    now = datetime.now().strftime("%d-%m-%Y %H:%M")

    if t == "/start":
        return """🚀 SPRIZENTECH BOT
By Zaid Khan | AI Automation Expert

Main hoon aapka intelligent AI worker!
Teen models mere paas hain:
⚡ Fast — Simple tasks
💻 Code — Programming help  
🧠 Deep — Complex analysis

Commands:
/ai <sawaal> — AI se kuch bhi pucho
/code <problem> — Code ya bug fix
/analyze <topic> — Deep analysis
/client add <name>|<project>|<budget> — Client add
/clients — Client list
/project add <name>|<details> — Project add
/projects — Project list
/logs — Recent activity
/status — System status

Ya seedha kuch bhi likho! 🔥"""

    elif t.startswith("/ai "):
        query = t[4:].strip()
        reply, mode = get_ai_reply(query)
        log_request(user, query, mode, reply)
        return f"{mode} Mode\n\n{reply}"

    elif t.startswith("/code "):
        query = t[6:].strip()
        model = CODE_MODEL
        system = SYSTEM_CODE
        try:
            r = requests.post("http://127.0.0.1:11434/api/generate",
                json={"model": model,
                      "prompt": "/no_think\n" + system + "\nUser: " + query + "\nSprizenTech:",
                      "stream": False,
                      "options": {"num_predict": 200, "num_ctx": 1024}},
                timeout=180)
            reply = r.json().get("response", "...").strip()
            if "<think>" in reply:
                reply = reply.split("</think>")[-1].strip()
            log_request(user, query, "💻 Code", reply[:100])
            return f"💻 Code Mode (gemma3:1b)\n\n{reply}"
        except Exception as e:
            return f"Error: {str(e)[:50]}"

    elif t.startswith("/analyze "):
        query = t[9:].strip()
        model = HEAVY_MODEL
        system = SYSTEM_HEAVY
        try:
            r = requests.post("http://127.0.0.1:11434/api/generate",
                json={"model": model,
                      "prompt": "/no_think\n" + system + "\nUser: " + query + "\nSprizenTech:",
                      "stream": False,
                      "options": {"num_predict": 250, "num_ctx": 1024}},
                timeout=180)
            reply = r.json().get("response", "...").strip()
            if "<think>" in reply:
                reply = reply.split("</think>")[-1].strip()
            log_request(user, query, "🧠 Deep", reply[:100])
            return f"🧠 Deep Analysis (qwen3:1.7b)\n\n{reply}"
        except Exception as e:
            return f"Error: {str(e)[:50]}"

    elif t.startswith("/client add "):
        try:
            parts = t[12:].split("|")
            name = parts[0].strip()
            project = parts[1].strip()
            budget = parts[2].strip()
            clients = load(CLIENTS_FILE)
            clients.append({
                "id": len(clients)+1,
                "name": name,
                "project": project,
                "budget": budget,
                "status": "active",
                "time": now
            })
            save(CLIENTS_FILE, clients)
            return f"✅ Client #{len(clients)} added!\n👤 {name}\n📁 {project}\n💰 ₹{budget}"
        except:
            return "Format: /client add Name|Project|Budget"

    elif t == "/clients":
        clients = load(CLIENTS_FILE)
        if not clients: return "👤 Koi client nahi abhi.\nFiverr pe promote karo! 🚀"
        result = "👤 CLIENTS:\n\n"
        for c in clients:
            result += f"#{c['id']} {c['name']}\n📁 {c['project']}\n💰 ₹{c['budget']} | {c['status']}\n\n"
        return result

    elif t.startswith("/project add "):
        try:
            parts = t[13:].split("|")
            name = parts[0].strip()
            details = parts[1].strip()
            projects = load(PROJECTS_FILE)
            projects.append({
                "id": len(projects)+1,
                "name": name,
                "details": details,
                "status": "ongoing",
                "time": now
            })
            save(PROJECTS_FILE, projects)
            return f"📁 Project #{len(projects)} added!\n{name}\n{details}"
        except:
            return "Format: /project add Name|Details"

    elif t == "/projects":
        projects = load(PROJECTS_FILE)
        if not projects: return "📁 Koi project nahi abhi."
        result = "📁 PROJECTS:\n\n"
        for p in projects:
            result += f"#{p['id']} {p['name']}\n{p['details']}\nStatus: {p['status']}\n\n"
        return result

    elif t == "/logs":
        logs = load(LOGS_FILE)
        if not logs: return "📊 Koi logs nahi abhi."
        result = "📊 RECENT LOGS:\n\n"
        for l in logs[-5:]:
            result += f"[{l['time']}] {l['model']}\n❓ {l['query'][:50]}\n✅ {l['reply'][:50]}\n\n"
        return result

    elif t == "/status":
        clients = load(CLIENTS_FILE)
        projects = load(PROJECTS_FILE)
        logs = load(LOGS_FILE)
        return f"""🚀 SPRIZENTECH STATUS
📅 {now}

👤 Clients: {len(clients)}
📁 Projects: {len(projects)}
📊 Total Requests: {len(logs)}

🤖 Models Ready:
⚡ {FAST_MODEL}
💻 {CODE_MODEL}
🧠 {HEAVY_MODEL}

System: ONLINE 🟢"""

    else:
        reply, mode = get_ai_reply(t)
        log_request(user, t, mode, reply)
        return f"{mode}\n{reply}"

print("🚀 SPRIZENTECH ONLINE! Smart 3-Model System Ready!")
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
            user = msg.get("chat", {}).get("first_name", "User")
            if text and chat_id:
                print(f"User: {text}")
                reply = handle(chat_id, user, text)
                send(chat_id, reply)
                print(f"SprizenTech: {reply[:60]}")
    except Exception as e:
        print("Err: " + str(e))
        time.sleep(2)
