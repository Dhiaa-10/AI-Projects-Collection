from google import genai
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()
@app.get("/")
def Hi():
    return {"message":"API is running 🚀"}