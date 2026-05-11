```python
# core/router.py
from __future__ import annotations
import re
from enum import Enum
from dataclasses import dataclass

class Intent(Enum):
    CODE = "code"
    REASON = "reason"

@dataclass(slots=True)
class RoutingDecision:
    intent: Intent
    model_name: str
    confidence: float
    matched_tokens: tuple[str, ...]

class SmartRouter:
    """
    God-Tier SmartRouter using Compiled Regex and Slots for 0ms latency.
    """
    def __init__(self, code_model: str = "deepseek-coder:6.7b", reason_model: str = "ducquoc/gemma4-fast-sonnet:latest"):
        self.code_model = code_model
        self.reason_model = reason_model

        # Layer 1: Tech & Code Keywords
        self._CODE = re.compile(
            r"\b(code|script|python|bash|html|css|js|javascript|ts|api|flask|docker|bug|error|fix|debug|function|class|json|terminal|termux|github)\b", 
            re.IGNORECASE
        )
        
        # Layer 2: Code Symbols (If prompt has these, it's 100% Code)
        self._SYMBOLS = re.compile(r"(```|def |class |import |from |=>|::|\{\}|\(\))")
        
        # Layer 3: Reasoning & Hinglish chit-chat
        self._REASON = re.compile(
            r"\b(why|how|explain|what|who|tell|think|analyze|describe|kyun|kaise|kya|samjhao|batao|plan|strategy|essay|email|meaning)\b", 
            re.IGNORECASE
        )
        
        # Layer 4: Action verbs (Hinglish + English)
        self._ACTION = re.compile(
            r"^\s*(make|build|create|write|generate|banao|likho|solve|karo)\b", 
            re.IGNORECASE
        )

    def route(self, text: str) -> RoutingDecision:
        if not text: 
            return RoutingDecision(Intent.REASON, self.reason_model, 0.0, ())

        # Find all matches
        code_matches = self._CODE.findall(text)
        symbol_matches = self._SYMBOLS.findall(text)
        reason_matches = self._REASON.findall(text)
        action_match = self._ACTION.match(text)

        # Scoring Logic
        # Action words + Symbols give massive weight to CODE intent
        c_score = len(code_matches) + (len(symbol_matches) * 3) + (2 if action_match else 0)
        r_score = len(reason_matches)

        # Collect what triggered the decision for god.py logs
        matched = tuple(code_matches + symbol_matches + reason_matches + ([action_match.group(1)] if action_match else []))

        # Decision making
        if c_score > r_score:
            conf = c_score / max(c_score + r_score, 1)
            return RoutingDecision(Intent.CODE, self.code_model, min(conf, 1.0), matched)
        
        conf = r_score / max(c_score + r_score, 1) if r_score else 0.5
        return RoutingDecision(Intent.REASON, self.reason_model, min(conf, 1.0), matched)


# ─── Terminal Testing ───────────────────────────────────────────────
if __name__ == "__main__":
    router = SmartRouter()
    
    test_prompts = [
        "python script banao jo folder zip kare",
        "```python\nprint('hello')\n``` isme error hai",
        "quantum computing kya hai samjhao",
        "bhai fiverr pe client ko kya reply karu?",
        "def hello(): pass",
    ]
    
    print("\n" + "="*50)
    print("⚡ SprizenTech SmartRouter (God Mode) ⚡")
    print("="*50)
    
    for prompt in test_prompts:
        dec = router.route(prompt)
        print(f"\nPrompt: '{prompt}'")
        print(f"➜ Intent: {dec.intent.value.upper()} | Model: {dec.model_name}")
        print(f"➜ Confidence: {dec.confidence:.0%} | Tokens: {dec.matched_tokens}")

```

