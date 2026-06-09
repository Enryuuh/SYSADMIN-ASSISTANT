from datetime import datetime
from pathlib import Path


RUTA_REGISTRO = Path("datos/registros/historial.txt")


def registrar_actividad(mensaje):
    RUTA_REGISTRO.parent.mkdir(parents=True, exist_ok=True)
    fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with RUTA_REGISTRO.open("a", encoding="utf-8") as archivo:
        archivo.write(f"[{fecha}] {mensaje}\n")
