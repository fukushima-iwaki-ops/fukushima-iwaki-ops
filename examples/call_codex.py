# examples/call_codex.py
# Environment variables: OPENAI_API_KEY, MODEL_NAME (e.g. codex-5.4), API_BASE (optional for Azure)
# Install: pip install openai python-dotenv
#
# NOTE: Different OpenAI/third-party SDKs may require different calls (responses API vs Completion).
# If you get an error, share the error text and I'll update the code.

import os
from dotenv import load_dotenv
import openai

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
model = os.getenv("MODEL_NAME", "codex-5.4")
api_base = os.getenv("API_BASE")  # optional, e.g. for Azure

if not api_key:
    raise SystemExit("Please set OPENAI_API_KEY in your environment or .env file.")

openai.api_key = api_key
if api_base:
    openai.api_base = api_base

prompt = ("""
Write a Python function that takes an integer and returns that integer multiplied by two.\nInclude a short docstring and an example of usage.\n"""
)

# Simple Completion-style call. If your provider requires a different API, I will adapt it.
resp = openai.Completion.create(
    model=model,
    prompt=prompt,
    max_tokens=256,
    temperature=0.2,
)

print("Model output:\n")
print(resp.choices[0].text.strip())
