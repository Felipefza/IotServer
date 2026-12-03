import os

import uvicorn
from fastapi import FastAPI
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    temp:      float = 24
    encendido: bool  = False
    aumentar:  bool  = False
    disminuir: bool  = False


settings: Settings = Settings()
app:      FastAPI  = FastAPI()


@app.get("/")
async def root():
    return {
        "SUCESS": True,
        "temp":      settings.temp,
        "encendido": settings.encendido,
        "aumentar":  settings.aumentar,
        "disminuir": settings.disminuir,
    }


@app.get("/encender")
async def encender():
    settings.encendido = True
    return { "SUCESS": True }


@app.get("/apagar")
async def apagar():
    settings.encendido = True
    return { "SUCESS": True }


@app.get("/aumentarTemp")
async def aumentar(name: str, value: bool):
    settings.aumentar = True
    return { "SUCESS": True }


@app.get("/disminuirTemp")
async def disminuir():
    settings.disminuir = True
    return { "SUCESS": True }


@app.get("/parar")
async def parar():
    settings.aumentar  = False
    settings.disminuir = False
    return { "SUCESS": True }


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=os.environ.get("PORT"), log_level="info")



