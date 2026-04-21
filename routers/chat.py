from fastapi import APIRouter
from pydantic import BaseModel
from openai import OpenAI
import os

router = APIRouter()


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# Models
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
class ChatRequest(BaseModel):
    role: str        # gate | show | keeper | vet
    question: str    # السؤال من الموظف (عربي أو إنجليزي)
    language: str = "ar"   # ar | en — لو Flutter عارف اللغة يبعتها


class ChatResponse(BaseModel):
    answer: str
    role: str
    language: str


class SuggestionsResponse(BaseModel):
    role: str
    language: str   # ar | en
    suggestions: list


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# Endpoints
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    from prompts import get_prompt

    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    system_prompt = get_prompt(request.role)

    # نبيّن للموديل اللغة المطلوبة
    lang_instruction = (
        "The employee is writing in Arabic. Respond ENTIRELY in Arabic."
        if request.language == "ar"
        else "The employee is writing in English. Respond ENTIRELY in English."
    )

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": system_prompt + f"\n\nLANGUAGE INSTRUCTION: {lang_instruction}"},
            {"role": "user", "content": request.question}
        ],
        max_tokens=500,
        temperature=0.2   # منخفض جداً عشان الردود تكون consistent ودقيقة
    )

    answer = response.choices[0].message.content

    return ChatResponse(
        answer=answer,
        role=request.role,
        language=request.language
    )


@router.get("/suggestions/{role}", response_model=SuggestionsResponse)
def get_suggestions(role: str, lang: str = "ar"):
    """
    Returns suggested questions shown as chips in the Flutter chatbot UI.
    lang: ar | en
    """
    from suggestions import get_suggestions as fetch

    all_suggestions = fetch(role)

    # نرجع الأسئلة بالغة المطلوبة
    formatted = []
    for s in all_suggestions:
        formatted.append({
            "id": s["id"],
            "section": s["section"],
            "section_icon": s["section_icon"],
            "text": s["ar"] if lang == "ar" else s["en"],
            "text_ar": s["ar"],
            "text_en": s["en"]
        })

    return SuggestionsResponse(
        role=role,
        language=lang,
        suggestions=formatted
    )
