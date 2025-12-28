def resume_prompt(resume_text: str, role: str, tone: str):
    return f"""
You are an expert resume writer and ATS optimization specialist.

TASK:
Improve the resume below for the role of **{role}**.

RULES:
- Keep all facts true
- Do not add fake experience
- Use a {tone} tone
- Make it ATS friendly
- Use bullet points
- Improve clarity and impact

RESUME:
{resume_text}

OUTPUT:
Improved resume text only.
"""
def cover_letter_prompt(name: str, role: str, company: str, resume_text: str):
    return f"""
You are an expert cover letter writer.  

TASK:
Write a cover letter for {name} applying to the role of **{role}** at **{company}**.

RULES:
- Use a professional tone
- Mention relevant experience from the resume
- Explain why you are interested in the company
- Keep it concise and impactful

RESUME:
{resume_text}

OUTPUT:
Cover letter text only.
"""