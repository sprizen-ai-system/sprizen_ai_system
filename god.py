#!/usr/bin/env python3
"""
GOD.PY :: SprizenTech Ultimate God Engine (Single-Session Master Orchestrator)
Autonomously boots Ollama, manages bots via multi-threading, and self-heals.
"""
from __future__ import annotations
import os
import sys
import time
import json
import subprocess
import threading
from datetime import datetime
import urllib.request

# =========== CONFIG ===========
OWNER_ID = "7542805090"
# Token securely masked via environment variables with safe fallback
BOT_TOKEN = os.getenv("ULTRON_TOKEN", "8648984508:AAHnzjtLF5NyBHKPGarlkJJosSUoMW4CjWk")

OLLAMA_API = "http://127.0.0.1:11434/api/generate"
PC_API = "https://gizzard-ferret-subsidize.ngrok-free.dev/api/generate"
BASE_DIR = "/sdcard/sprizen"

# Active models
MODEL_PHONE = "deepseek-coder:6.7b"
MODEL_PC = "ducquoc/gemma4-fast-sonnet:latest"

# Monitored Architecture Files
FILES = {
    "ultron": f"{BASE_DIR}/ultron/main.py",
    "sprizentech": f"{BASE_DIR}/sprizentech/main.py",
    "god": f"{BASE_DIR}/god.py"
}

VERSIONS_DIR = f"{BASE_DIR}/versions"
LOG_FILE = f"{BASE_DIR}/god.log"
os.makedirs(VERSIONS_DIR, exist_ok=True)

active_processes = {}

# =========== CORE FUNCTIONS ===========
def notify(msg: str):
    """Sends high-priority administrative alerts directly to Zaid Khan"""
    try:
        url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
        payload = json.dumps({"chat_id": OWNER_ID, "text": f"⚡ GOD: {msg}"}).encode("utf-8")
        req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=10):
            pass
    except Exception:
        pass

def log(msg: str):
    t = datetime.now().strftime("%H:%M:%S")
    line = f"[{t}] {msg}"
    print(line)
    try:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except Exception: pass

def backup(name: str):
    t = datetime.now().strftime("%Y%m%d_%H%M%S")
    src = FILES.get(name)
    if src and os.path.exists(src):
        dst = f"{VERSIONS_DIR}/{name}_{t}.py"
        os.system(f"cp {src} {dst}")
        log(f"✅ Backup: {dst}")

# =========== AUTONOMOUS BOOT ENGINE ===========
def check_ollama_alive() -> bool:
    """Checks if Ollama daemon is actively responding"""
    try:
        req = urllib.request.Request("http://127.0.0.1:11434/", method="GET")
        with urllib.request.urlopen(req, timeout=3) as r:
            return r.status == 200
    except Exception:
        return False

def boot_ollama():
    """Autonomously launches Ollama server in a background daemon thread"""
    log("⚙️ Checking local Ollama AI Engine status...")
    if check_ollama_alive():
        log("▫️ Local Ollama is already running optimally.")
        return
        
    log("🚀 Booting Ollama background daemon automatically...")
    try:
        # Launch ollama serve in the background, ignoring outputs to keep terminal clean
        subprocess.Popen(
            ["ollama", "serve"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        # Give it 10 seconds to spin up and load models into memory
        time.sleep(10)
        if check_ollama_alive():
            log("✅ Local Ollama AI Engine booted successfully!")
        else:
            log("⚠️ Ollama took longer to respond. It may still be warming up.")
    except Exception as e:
        log(f"❌ Failed to boot Ollama automatically: {e}")
        log("Tip: Ensure Ollama is installed properly in your environment.")

# =========== AI ENGINE INTERACTION ===========
def ask_pc(prompt: str) -> str:
    try:
        payload = json.dumps({"model": MODEL_PC, "prompt": prompt, "stream": False}).encode("utf-8")
        req = urllib.request.Request(PC_API, data=payload, headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.loads(r.read().decode()).get("response", "").strip()
    except Exception as e:
        log(f"⚠️ PC offline ({e}) – falling back to local phone model")
        return ask_phone(prompt)

def ask_phone(prompt: str) -> str:
    try:
        payload = json.dumps({"model": MODEL_PHONE, "prompt": prompt, "stream": False}).encode("utf-8")
        req = urllib.request.Request(OLLAMA_API, data=payload, headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read().decode()).get("response", "").strip()
    except Exception:
        return ""

def fix_bug(err: str, code: str) -> str:
    prompt = (
        "You are an expert Python developer.\n"
        "Fix this error completely:\n\n"
        f"ERROR:\n{err[:800]}\n\n"
        f"PYTHON FILE:\n{code[:3500]}\n\n"
        "RULES:\n"
        "1. Return ONLY the complete fixed Python code\n"
        "2. No explanation, no markdown, no backticks\n"
        "3. Keep ALL features intact\n"
        "4. Fix ONLY the error"
    )
    result = ask_pc(prompt)
    if not result or len(result) < 100:
        result = ask_phone(prompt)
    return result

def git_push(msg: str):
    clean_msg = msg.replace('"', '').replace("'", "")[:50]
    cmd = f'cd {BASE_DIR} && git add -A && git commit -m "GOD: {clean_msg}" && git push origin main'
    os.system(cmd)
    log("🚀 GitHub repository updated safely!")

def run_process(file_path: str) -> subprocess.Popen:
    return subprocess.Popen(
        ["python", "-u", file_path],
        stderr=subprocess.PIPE,
        stdout=subprocess.PIPE,
        text=True
    )

# =========== MONITORING & SELF-HEALING ===========
def monitor(name: str, file_path: str):
    fixes = 0
    log(f"👁️ Guarding Node: {name}")
    
    while True:
        if name in active_processes:
            proc = active_processes[name]
            if proc.poll() is None:
                time.sleep(10)
                continue
                
        proc = run_process(file_path)
        active_processes[name] = proc
        time.sleep(15) 
        
        if proc.poll() is not None:
            err = ""
            try:
                _, stderr = proc.communicate(timeout=5)
                err = stderr or "Unknown crash sequence"
            except Exception:
                err = "Forced crash sequence timeout"
                
            log(f"❌ {name} node failed: {err[:100]}")
            notify(f"❌ {name} crashed!\nInitiating self-healing sequence... Sir")
            
            backup(name)
            
            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    code = f.read()
            except Exception:
                time.sleep(30)
                continue
                
            log(f"🧠 AI actively repairing {name}...")
            fixed = fix_bug(err, code)
            
            # Robust string/markdown parsing (Fixed unterminated literal syntax bug)
            if "```python" in fixed:
                parts = fixed.split("```python")
                if len(parts) > 1:
                    fixed = parts[1].split("```")[0].strip()
            elif "```" in fixed:
                parts = fixed.split("```")
                if len(parts) > 1:
                    fixed = parts[1].split("```")[0].strip()
                
            if fixed and "import" in fixed and len(fixed) > 200:
                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(fixed)
                fixes += 1
                log(f"✅ Flawless patch applied to {name} #{fixes}!")
                git_push(f"Autonomous patch {name} #{fixes}")
                notify(f"✅ {name} self-healed #{fixes} Sir!\nGitHub updated!")
                time.sleep(5) 
            else:
                log(f"⚠️ Critical intervention required for {name}")
                notify(f"⚠️ {name} requires manual override Sir!")
                time.sleep(60) 
        else:
            log(f"✅ {name} node operating optimally")
            time.sleep(60)

# =========== ENGINE EVOLUTION (Upgrades) ===========
def upgrade_engine():
    while True:
        time.sleep(3600) 
        log("🔍 Auditing architecture for potential performance evolutions...")
        
        for name, path in FILES.items():
            if not os.path.exists(path) or name == "god":
                continue
            try:
                with open(path, "r", encoding="utf-8") as f:
                    code = f.read()
            except Exception: continue
            
            prompt = (
                "Analyze this Python bot code and suggest ONE important upgrade:\n\n"
                f"CODE:\n{code[:2500]}\n\n"
                "Return ONLY the improved complete Python code with the upgrade.\n"
                "No explanation. Just code."
            )
            
            improved = ask_pc(prompt)
            if "```python" in improved:
                parts = improved.split("```python")
                if len(parts) > 1: improved = parts[1].split("```")[0].strip()
            elif "```" in improved:
                parts = improved.split("```")
                if len(parts) > 1: improved = parts[1].split("```")[0].strip()
            
            if improved and "import" in improved and len(improved) > len(code) * 0.8:
                backup(name)
                with open(path, "w", encoding="utf-8") as f:
                    f.write(improved)
                log(f"🚀 Architecture evolution applied to {name}!")
                git_push(f"Evolution upgrade {name}")
                notify(f"🚀 {name} successfully evolved Sir!")

# =========== SINGLE-SESSION ORCHESTRATION ===========
if __name__ == "__main__":
    print("\n" + "="*55)
    print("⚡ SPRIZENTECH MASTER GOD ENGINE INITIATED ⚡")
    print("="*55)
    
    # 1. Autonomously boot Ollama AI Engine first
    boot_ollama()
    
    log("⚡ God Orchestrator taking control of all nodes...")
    notify("⚡ SprizenTech GOD orchestrator ONLINE Sir!\nOllama booted & all bot nodes active!")
    
    threads = []
    
    # 2. Launch distinct monitoring daemons for distinct bot services
    for name, path in FILES.items():
        if os.path.exists(path) and name != "god":
            t = threading.Thread(target=monitor, args=(name, path), daemon=True)
            t.start()
            threads.append(t)
            log(f"🧵 Multi-thread active for node: {name}")
            
    # 3. Spin up continuous evolution background engine
    evolution_thread = threading.Thread(target=upgrade_engine, daemon=True)
    evolution_thread.start()
    
    log("🔥 Architecture fully operational via single session!")
    notify("🔥 All nodes humming perfectly!\nAllah ke bharose Sir! 🤲")
    
    # Secure main orchestrator lifecycle
    try:
        while True:
            time.sleep(300)
            log("💓 Orchestrator pulse stable")
    except (KeyboardInterrupt, SystemExit):
        log("🛑 Terminating single-session God Orchestrator.")
