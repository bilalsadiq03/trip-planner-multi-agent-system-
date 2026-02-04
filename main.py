from fastapi import FastAPI
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="TrulyMadly Gen AI Multi-agent Assignment")

@app.get('/')
def health_check():
    return {"status": "ok"}