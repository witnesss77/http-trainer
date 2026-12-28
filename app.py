from fastapi import FastAPI
from fastapi.requests import Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name = "static")
templates = Jinja2Templates("templates")

@app.get("/")
def main(request: Request):
    return templates.TemplateResponse(request, 'index.html')

@app.get("/theory")
def theory(request: Request):
    return templates.TemplateResponse(request, "theory.html")

@app.get("/theory2")
def theory2(request: Request):
    return templates.TemplateResponse(request, "theory2.html")