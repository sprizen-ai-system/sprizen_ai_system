from __future__ import annotations
from pathlib import Path
from dataclasses import dataclass, field

@dataclass(frozen=True, slots=True)
class SprizenConfig:
    ollama_host: str = "http://localhost:11434"
    ollama_timeout: int = 300
    coder_model: str = "deepseek-coder:6.7b"
    reasoner_model: str = "ducquoc/gemma4-fast-sonnet:latest"
    subq_api: str = ""
    workspace: Path = field(default_factory=lambda: Path.home() / "sprizen" / "workspace")
    auto_execute: bool = True

CONFIG = SprizenConfig()
CONFIG.workspace.mkdir(parents=True, exist_ok=True)
