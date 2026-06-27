"""Rung 0 — talk to a model with zero framework.

The smallest possible round-trip: send text, get text back. No RAG, no agent
loop, no abstraction. Just the raw request/response so the primitive is visible.

Run:
    source .venv/bin/activate
    python rung-0-raw-model/hello.py
"""

import os
import sys

from dotenv import load_dotenv
from google import genai

# Load GEMINI_API_KEY (and anything else) from the gitignored .env at repo root.
load_dotenv()

MODEL = "gemini-2.5-flash"


def main() -> int:
    if not os.getenv("GEMINI_API_KEY"):
        print("GEMINI_API_KEY is not set. Add it to .env.", file=sys.stderr)
        return 1

    # Client() reads GEMINI_API_KEY from the environment automatically.
    client = genai.Client()

    prompt = "Say hello in one line."
    resp = client.models.generate_content(model=MODEL, contents=prompt)

    print(f"> {prompt}")
    print(resp.text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
