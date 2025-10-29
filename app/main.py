from fastapi import FastAPI
from app.routers import auth, posts

from database import Base, engine

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Blogging API")

# Routers
app.include_router(auth.router)
app.include_router(posts.router)

@app.get("/")
def root():
    return {"message": "Welcome to Doxi Blog API"}
