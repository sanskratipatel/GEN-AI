from fastapi import APIRouter, Form
from ai.client import improve_resume
from ai.prompts import resume_prompt

router = APIRouter()

@router.post("/improve")
def improve(
    resume: str = Form(...),
    role: str = Form(...),
    tone: str = Form("professional"),
):
    prompt = resume_prompt(resume, role, tone)
    response = improve_resume(prompt)

    return {
        "improved_resume": response
    }
