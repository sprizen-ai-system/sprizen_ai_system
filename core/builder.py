# core/builder.py
"""
SprizenTech Autonomous Builder
- Extracts Python code from AI responses
- Safely saves files to workspace (atomic writes, sanitized filenames)
- Executes with timeouts and POSIX resource limits (when available)
- Returns structured ExecutionResult with stdout/stderr, returncode, runtime
"""
from __future__ import annotations
import re
import os
import sys
import uuid
import time
import tempfile
import subprocess
import logging
from dataclasses import dataclass
from typing import Optional, Tuple

# POSIX-only resource limiting (optional)
try:
    import resource  # type: ignore
except Exception:
    resource = None

# Logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger("SprizenBuilder")


@dataclass(slots=True)
class ExecutionResult:
    success: bool
    output: str
    error: str
    returncode: Optional[int] = None
    path: Optional[str] = None
    runtime_seconds: Optional[float] = None


class AutonomousBuilder:
    def __init__(self, workspace_dir: str = "/sdcard/sprizen/workspace"):
        self.workspace_dir = os.path.abspath(workspace_dir)
        os.makedirs(self.workspace_dir, exist_ok=True)
        logger.info("Workspace ready: %s", self.workspace_dir)

    # -------------------------
    # Extraction
    # -------------------------
    def extract_code(self, response_text: str) -> Optional[str]:
        """
        Extract Python code from AI response text.
        - Prefer fenced code blocks with python tags.
        - Fallback to any fenced block.
        - Fallback to indented blocks.
        - Fallback to tiny inline snippets (best-effort).
        """
        if not response_text:
            return None

        # 1) Fenced with language hint
        fenced_py = re.search(r"
http://googleusercontent.com/immersive_entry_chip/0
http://googleusercontent.com/immersive_entry_chip/1

Is file ko bhi same tarike se save aur exit kar lena (`CTRL + O`, `Enter`, `CTRL + X`).

Dono files save ho jayein toh batana bhai, fir aage ke steps shuru karenge!
