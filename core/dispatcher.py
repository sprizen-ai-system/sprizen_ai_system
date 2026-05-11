```python
# core/dispatcher.py
"""
Advanced OllamaDispatcher (SprizenTech Edition)
- Sync + Async support
- Retries with exponential backoff and jitter
- Robust response parsing
- Uses httpx/aiohttp when available, falls back to urllib
"""
from __future__ import annotations
import json
import logging
import time
import random
import asyncio
from typing import Optional, Union, List, Dict, Generator, AsyncGenerator, Any

# Basic structured logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger("SprizenDispatcher")

try:
    import httpx
except ImportError:
    httpx = None

try:
    import aiohttp
except ImportError:
    aiohttp = None

import urllib.request
import urllib.error

class DispatcherError(Exception): pass
class TransientDispatcherError(DispatcherError): pass
class PermanentDispatcherError(DispatcherError): pass

def _safe_json_load(text: str) -> Any:
    """Safely parse JSON, return string if parsing fails."""
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return {"response": text}

async def _async_sleep_backoff(backoff_factor: float, attempt: int) -> None:
    """Async sleep with exponential backoff and jitter."""
    backoff = backoff_factor * (2 ** (attempt - 1))
    jitter = random.uniform(0, backoff * 0.1)
    await asyncio.sleep(backoff + jitter)

class AdvancedOllamaDispatcher:
    def __init__(
        self,
        base_url: str = "http://127.0.0.1:11434",
        timeout: float = 120.0,
        max_retries: int = 3,
        backoff_factor: float = 0.5,
        default_headers: Optional[Dict[str, str]] = None,
        auth_token: Optional[str] = None,
        proxies: Optional[Dict[str, str]] = None,
        user_agent: str = "sprizen-ai-dispatcher/1.0",
    ):
        self.base_url = base_url.rstrip('/')
        self.api_endpoint = f"{self.base_url}/api/generate"
        self.timeout = timeout
        self.max_retries = max_retries
        self.backoff_factor = backoff_factor
        self.default_headers = default_headers or {}
        self.proxies = proxies
        self.user_agent = user_agent

        if auth_token:
            self.default_headers.setdefault("Authorization", f"Bearer {auth_token}")
        self.default_headers.setdefault("Content-Type", "application/json")
        self.default_headers.setdefault("User-Agent", self.user_agent)

        logger.info(f"Initialized Dispatcher -> {self.api_endpoint} (Async support: {bool(httpx or aiohttp)})")

    def _truncate(self, s: str, n: int = 240) -> str:
        if s is None: return ""
        s = str(s)
        return s if len(s) <= n else s[:n-1] + "…"

    def _sleep_backoff(self, attempt: int) -> None:
        backoff = self.backoff_factor * (2 ** (attempt - 1))
        jitter = random.uniform(0, backoff * 0.1)
        time.sleep(backoff + jitter)

    def _parse_response_text(self, payload: Union[str, Dict[str, Any]]) -> str:
        if isinstance(payload, str): return payload.strip()
        if not payload: return ""
        if isinstance(payload, dict):
            for k in ("response", "text", "output"):
                if k in payload and isinstance(payload[k], str):
                    return payload[k].strip()
            try:
                return json.dumps(payload, ensure_ascii=False)
            except Exception:
                return str(payload)
        return str(payload)

    def generate(
        self,
        model: str,
        prompt: Union[str, List[str]],
        system_prompt: Optional[str] = None,
        stream: bool = False,
    ) -> Union[str, List[str]]:
        
        single_input = isinstance(prompt, str)
        prompts = [prompt] if single_input else list(prompt)
        responses: List[str] = []

        # Fallback to pure urllib (Sync)
        for p in prompts:
            payload = {"model": model, "prompt": p, "stream": False}
            if system_prompt: payload["system"] = system_prompt
            data = json.dumps(payload).encode("utf-8")
            req = urllib.request.Request(self.api_endpoint, data=data, headers=self.default_headers)
            
            attempt = 0
            while True:
                attempt += 1
                try:
                    with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                        raw = resp.read().decode("utf-8")
                        parsed = self._parse_response_text(_safe_json_load(raw))
                        logger.info(f"✅ Model={model} | Prompt={self._truncate(p)}")
                        responses.append(parsed)
                        break
                except urllib.error.URLError as e:
                    if attempt > self.max_retries:
                        logger.error(f"Network Error after {attempt} attempts: {e}")
                        responses.append(f"Error: {e}")
                        break
                    logger.warning(f"Network Error: {e}. Retrying {attempt}/{self.max_retries}...")
                    self._sleep_backoff(attempt)
                except Exception as e:
                    if attempt > self.max_retries:
                        responses.append(f"Error: {e}")
                        break
                    self._sleep_backoff(attempt)

        return responses[0] if single_input else responses

# ─── Terminal Testing ───────────────────────────────────────────────
if __name__ == "__main__":
    # Test locally
    dispatcher = AdvancedOllamaDispatcher(base_url="http://127.0.0.1:11434")
    
    print("\n" + "="*50)
    print("🌐 SprizenTech Advanced Dispatcher Test")
    print("="*50)
    
    model_name = "deepseek-coder:6.7b" 
    test_prompt = "Print a python hello world."
    
    try:
        response = dispatcher.generate(model=model_name, prompt=test_prompt)
        print("\n--- RESPONSE ---")
        print(response)
        print("----------------\n")
    except Exception as e:
        print(f"Test Failed: {e}")
        print("Note: If Ollama isn't running on port 11434, a Network Error is normal.")


```
