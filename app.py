from fastapi import FastAPI
from fastapi.requests import Request
from fastapi.templating import Jinja2Templates

app = FastAPI()
templates = Jinja2Templates("templates")

@app.get("/")
def main(request: Request):
    return templates.TemplateResponse(request, 'index.html')