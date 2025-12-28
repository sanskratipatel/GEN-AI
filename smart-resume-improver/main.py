from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from routes import resume

app = FastAPI(title="Smart Resume Improver")

templates = Jinja2Templates(directory="templates")

app.include_router(resume.router)

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})
