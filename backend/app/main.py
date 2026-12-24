from dotenv import load_dotenv
load_dotenv()
import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import Base, engine
from .routes import enquiries, bookings, admin, auth_routes

Base.metadata.create_all(bind=engine)
app = FastAPI(title="Jashn Moments API", version="1.0.0", description="Event enquiries and admin API")

origins = [x.strip() for x in os.getenv("FRONTEND_ORIGIN", "http://127.0.0.1:5500,http://localhost:5500").split(",") if x.strip()]
app.add_middleware(CORSMiddleware, allow_origins=origins, allow_credentials=True, allow_methods=["*"], allow_headers=["*"])
app.include_router(enquiries.router)
app.include_router(bookings.router)
app.include_router(auth_routes.router)
app.include_router(admin.router)

@app.get("/")
def root():
    return {"service": "Jashn Moments API", "docs": "/docs", "health": "/health"}

@app.get("/health")
def health():
    return {"status": "ok"}
