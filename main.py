from fastapi import FastAPI
from routes import auth_routes

app = FastAPI()

app.include_router(auth_routes.router, prefix="/auth", tags=["Auth"])

@app.get("/")
def home():
  return {"message": "College Compass Backend Running"}