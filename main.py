from fastapi import FastAPI

from app.api.admin import router as upload
from app.api.chat import router as ask

app = FastAPI()

app.include_router(upload)
app.include_router(ask)