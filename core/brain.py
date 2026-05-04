import urllib.request
import json
import sys

OLLAMA = "http://127.0.0.1:11434/api/generate"

def ask_brain(prompt, stream=True):
    data = json.dumps({
        "model": "qwen3:1.7b",
        "prompt": prompt,
        "stream": stream,
        "think": False,
        "options": {
            "temperature": 0.1,
            "num_predict": 150,
            "num_ctx": 512,
            "mmap": True
        }
    }).encode()
    
    req = urllib.request.Request(
        OLLAMA,
        data=data,
        headers={"Content-Type": "application/json"}
    )
    
    try:
        res = urllib.request.urlopen(req, timeout=60)
        full = ""
        while True:
            line = res.readline()
            if not line:
                break
            chunk = json.loads(line)
            word = chunk.get("response", "")
            print(word, end="", flush=True)
            full += word
            if chunk.get("done"):
                break
        print()
        return full
    except Exception as e:
        return f"Error: {e}"

if __name__ == "__main__":
    print("🧠 Sprizen Brain Ready!\n")
    while True:
        q = input("Zaid: ")
        if q.lower() in ["exit","quit","band"]:
            break
        print("Sprizen: ", end="")
        ask_brain(q)

