import os
import sys
import time
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

# عشان العربي يظهر صح في Terminal بتاع ويندوز
sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

load_dotenv()

client = OpenAI(
    api_key=os.getenv("LLM_API_KEY"),
    base_url=os.getenv("LLM_BASE_URL"),
)
MODEL = os.getenv("LLM_MODEL")

INFO_FILE = Path(__file__).parent / "law_firm_info.md"
DEFAULT_QUESTION = "أريد حجز استشارة قانونية غدًا مع محامي متخصص في القضايا المدنية. هل يمكنك تأكيد الحجز وإخباري بموعد الاستشارة؟"


def ask(question: str, system: str | None = None) -> None:
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": question})

    start = time.perf_counter()
    response = client.chat.completions.create(model=MODEL, messages=messages)
    seconds = time.perf_counter() - start

    usage = response.usage
    print(response.choices[0].message.content)
    print(
        f"\n[tokens in: {usage.prompt_tokens} | "
        f"out: {usage.completion_tokens} | time: {seconds:.1f}s]"
    )


def attempt_1(question: str) -> None:
    """بنسأل الـ LLM من غير أي معلومات عن المكتب."""
    ask(question)


def attempt_2(question: str) -> None:
    """بنحط المستند كله في الـ system message."""
    info = INFO_FILE.read_text(encoding="utf-8")
    system = (
        "You are the assistant of Al Sharq Law Firm. "
        "Answer using only the information below. "
        "If the answer is not there, say you don't know.\n\n" + info
    )
    ask(question, system)


if __name__ == "__main__":
    attempt = sys.argv[1] if len(sys.argv) > 1 else "1"
    question = sys.argv[2] if len(sys.argv) > 2 else DEFAULT_QUESTION
    {"1": attempt_1, "2": attempt_2}[attempt](question)