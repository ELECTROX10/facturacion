from fastapi import FastAPI, Query
from fastapi.responses import FileResponse
from db import obtener_todas
import os

app = FastAPI()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


@app.get("/api/facturas")
def get_facturas(
    fecha_inicio: str = Query(None),
    fecha_fin: str = Query(None),
    emisor: str = Query(None),
    rfc: str = Query(None)
):
    filtros = {
        "fecha_inicio": fecha_inicio,
        "fecha_fin": fecha_fin,
        "emisor": emisor,
        "rfc": rfc
    }

    return obtener_todas(filtros)


@app.get("/")
def dashboard():
    return FileResponse(os.path.join(BASE_DIR, "static", "index.html"))