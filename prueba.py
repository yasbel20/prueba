
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def ping():
    return {"mensaje": "pong"}

@app.get("/ping")
def otro_ping():
    return {"respuesta": "pong"}