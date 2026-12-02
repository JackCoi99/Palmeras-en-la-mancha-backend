from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from config.config_variables import (
    APP_DESCRIPTION,
    APP_TITLE,
    APP_VERSION,
    CORS_ORIGINS,
)
from database.database import Base, engine
from models import artist_model, format_model, genre_model
from routes.albums import router as albums_router
from routes.artists import router as artists_router
from routes.genres import router as genres_router
from routes.format import router as format_router


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=APP_TITLE,
    version=APP_VERSION,
    description=APP_DESCRIPTION,
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_methods=["*"],
    allow_headers=["Content-Type"],
)
app.include_router(artists_router)
app.include_router(genres_router)
app.include_router(albums_router)
app.include_router(format_router)
