from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from app.api.routes import router
from app.core.config import settings

app = FastAPI(
    title='EDS_update',
    description='Обновление ЭЦП',
    version='0.1.1'
)

app.include_router(router)


templates = Jinja2Templates(directory="app/templates")

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    # передаем токен в шаблон
    return templates.TemplateResponse("index.html", {
        "request": request,
        "secret_token": settings.secret_token
    })