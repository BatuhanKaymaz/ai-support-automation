import logging

from fastapi import FastAPI

from app.routers.router import router

logging.basicConfig(level=logging.INFO)

app = FastAPI(title="Support System", version="1.0")
app.include_router(router)
