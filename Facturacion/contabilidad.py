from db import conectar

IVA = 0.16

def crear_poliza_desde_factura(factura):
    conn = conectar()
    cursor = conn.cursor()

    subtotal = factura["subtotal"]
    iva = subtotal * IVA
    total = factura["total"]

    # Insertar póliza
    cursor.execute("INSERT INTO polizas (fecha, descripcion) VALUES (?, ?)",
                   (factura["fecha_emision"], f"Factura {factura['folio_fiscal']}"))
    poliza_id = cursor.lastrowid

    # Obtener cuentas
    cuentas = {c["nombre"]: c["id"] for c in obtener_cuentas()}

    # Partida doble
    movimientos = [
        (poliza_id, cuentas["Clientes"], total, 0),
        (poliza_id, cuentas["Ingresos"], 0, subtotal),
        (poliza_id, cuentas["IVA Trasladado"], 0, iva),
    ]

    cursor.executemany("""
        INSERT INTO movimientos (poliza_id, cuenta_id, debe, haber)
        VALUES (?, ?, ?, ?)
    """, movimientos)

    conn.commit()
    conn.close()


def obtener_cuentas():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM cuentas")
    data = cursor.fetchall()
    conn.close()
    return [dict(x) for x in data]