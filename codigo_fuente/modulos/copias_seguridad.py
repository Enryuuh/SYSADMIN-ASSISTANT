from datetime import datetime
from pathlib import Path
import shutil


def realizar_copia_seguridad(ruta_origen, ruta_destino):
    origen = Path(ruta_origen)
    destino_base = Path(ruta_destino)

    if not origen.exists() or not origen.is_dir():
        raise ValueError("La carpeta origen no es valida.")

    destino_base.mkdir(parents=True, exist_ok=True)
    marca_tiempo = datetime.now().strftime("%Y%m%d_%H%M%S")
    # Cada respaldo queda en una carpeta nueva para no pisar copias anteriores.
    destino = destino_base / f"respaldo_{origen.name}_{marca_tiempo}"

    archivos_copiados = 0
    for archivo in origen.rglob("*"):
        if archivo.is_file():
            ruta_relativa = archivo.relative_to(origen)
            archivo_destino = destino / ruta_relativa
            archivo_destino.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(archivo, archivo_destino)
            archivos_copiados += 1

    return {
        "fecha": datetime.now().strftime("%Y-%m-%d"),
        "hora": datetime.now().strftime("%H:%M:%S"),
        "archivos_copiados": archivos_copiados,
        "destino": str(destino),
    }
