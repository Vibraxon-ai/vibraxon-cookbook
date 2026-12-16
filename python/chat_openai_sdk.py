"""Minimal OpenAI-compatible chat request via Vibraxon.

Install dependency:
    pip install openai
"""

import os
from openai import OpenAI

api_key = os.environ["VIBRAXON_API_KEY"]
base_url = os.environ.get("VIBRAXON_BASE_URL", "https://vibraxon.ai/v1")
model = os.environ["VIBRAXON_MODEL"]  # Confirm enabled IDs via GET /v1/models

client = OpenAI(api_key=api_key, base_url=base_url)

response = client.chat.completions.create(
    model=model,
    messages=[
        {"role": "system", "content": "You are a helpful engineering assistant."},
        {"role": "user", "content": "Summarize why teams use a unified AI API gateway in 2 sentences."},
    ],
    temperature=0.3,
)

print(response.choices[0].message.content)
