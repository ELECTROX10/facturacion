import os
from config import XML_FOLDER
from db import crear_tabla, insertar
from parser_cfdi import parsear_xml
from normalizador import normalizar

procesados = 0
duplicados = 0
errores = 0

def procesar_lote():
    archivos = [f for f in os.listdir(XML_FOLDER) if f.endswith(".xml")]

    print(f"📂 Procesando {len(archivos)} archivos...\n")

    for archivo in archivos:
        ruta = os.path.join(XML_FOLDER, archivo)

        try:
            datos = parsear_xml(ruta)
            datos = normalizar(datos)

            insertar(datos)

            print(f"✅ Procesado: {archivo}")

        except Exception as e:
            print(f"❌ Error en {archivo}: {e}")

if __name__ == "__main__":
    crear_tabla()
    procesar_lote()