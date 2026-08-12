from fastapi import FastAPI

from app.db.session import Base, engine
from app.db.models import OcrResult, Upload

app = FastAPI()
Base.metadata.create_all(bind=engine)


