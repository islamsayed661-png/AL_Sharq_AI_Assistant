import os
import time
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("LLM_API_KEY"),
    base_url=os.getenv("LLM_BASE_URL"),
)

MODEL = os.getenv("LLM_MODEL")

DATA_DIR = Path(__file__).parent / "data"

documents = [
    file.read_text(encoding="utf-8")
    for file in DATA_DIR.glob("*.md")
]

all_documents = "\n\n".join(documents)

question = "ما رقم التواصل الرسمي لقسم القضايا الجنائية في شركة الشرق للمحاماة؟"

start = time.perf_counter()

response = client.chat.completions.create(
    model=MODEL,
    messages=[
        {
            "role": "user",
            "content": (
                "أجب عن السؤال باستخدام المستندات التالية:\n\n"
                + all_documents
                + "\n\nالسؤال: "
                + question
            ),
        }
    ],
)

seconds = time.perf_counter() - start

usage = response.usage

print("Answer:")
print(response.choices[0].message.content)

print(f"\nInput Tokens: {usage.prompt_tokens}")
print(f"Output Tokens: {usage.completion_tokens}")
print(f"Response Time: {seconds:.1f} seconds")