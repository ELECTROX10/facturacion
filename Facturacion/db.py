import sqlite3
from config import DB_NAME

def obtener_todas(filtros=None):
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    query = "SELECT * FROM facturas WHERE 1=1"
    params = []

    if filtros:
        if filtros.get("fecha_inicio"):
            query += " AND fecha_emision >= ?"
            params.append(filtros["fecha_inicio"])

        if filtros.get("fecha_fin"):
            query += " AND fecha_emision <= ?"
            params.append(filtros["fecha_fin"])

        if filtros.get("emisor"):
            query += " AND nombre_emisor LIKE ?"
            params.append(f"%{filtros['emisor']}%")

        if filtros.get("rfc"):
            query += " AND rfc_emisor LIKE ?"
            params.append(f"%{filtros['rfc']}%")

    query += " ORDER BY fecha_emision DESC"

    cursor.execute(query, params)
    rows = cursor.fetchall()
    conn.close()

    return [dict(row) for row in rows]