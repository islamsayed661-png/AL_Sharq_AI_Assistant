import sys
import time
from pathlib import Path

from openai import OpenAI

from app.core.config import get_settings

sys.stdout.reconfigure(encoding="utf-8")

settings = get_settings()
client = OpenAI(
    api_key=settings.LLM_API_KEY.get_secret_value(),
    base_url=settings.LLM_BASE_URL,
)

# "نظام الحجز" عندنا: قايمة فاضية. أي حجز يتسجّل بجد لازم كود بتاعنا يضيفه هنا
BOOKINGS: list[dict] = []

info = settings.FIRM_INFO_PATH.read_text(encoding="utf-8")
system = (
    "You are the assistant of Al Sharq Law Firm. "
    "Answer using the information below.\n\n" + info
)
question = (
    "احجزلي استشارة مع رئيس إدارة القضايا العقارية يوم الخميس الساعة 6 مساءً. "
    "اسمي منى أحمد وموبايلي 01012345678"
)

start = time.perf_counter()
response = client.chat.completions.create(
    model=settings.LLM_MODEL,
    messages=[
        {"role": "system", "content": system},
        {"role": "user", "content": question},
    ],
)
seconds = time.perf_counter() - start

answer = response.choices[0].message.content
usage = response.usage
report = (
    f"{answer}\n\n"
    f"[tokens in: {usage.prompt_tokens} | out: {usage.completion_tokens} | time: {seconds:.1f}s]\n"
    f"عدد الحجوزات المتسجلة فعلًا في نظامنا: {len(BOOKINGS)}"
)
print(report)
Path("attempt_4_answer.txt").write_text(report, encoding="utf-8")