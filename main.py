from fastapi import FastAPI

from routes.albums import router as albums_router
from routes.artists import router as artists_router
from routes.genres import router as genres_router
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(title="Palmeras de la mancha API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500"],
    allow_methods=["*"],
    allow_headers=["Content-Type"],
)
app.include_router(artists_router)
app.include_router(genres_router)
app.include_router(albums_router)