
from pathlib import Path
import os

from dotenv import load_dotenv
from openai import OpenAI

print("Starting API connection test...")

ROOT = Path(__file__).resolve().parents[1]

load_dotenv(ROOT / ".env")

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OpenAI API key not found.")

print("API key loaded successfully.")

client = OpenAI(api_key=api_key)

models = client.models.list()

print("\nOpenAI API connection successful.")
print("\nAvailable GPT models:\n")

for model in sorted(models.data, key=lambda m: m.id):
    if model.id.startswith("gpt"):
        print(model.id)
