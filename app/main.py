from fastapi import FastAPI
from app.api.routes import router


app = FastAPI(
    title='EDS_update',
    description='Обновление ЭЦП',
    version='0.1.1'
)

app.include_router(router)


