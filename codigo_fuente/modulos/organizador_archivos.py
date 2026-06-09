from pathlib import Path
import shutil


CATEGORIAS = {
    "Documentos/PDF": {".pdf"},
    "Documentos/WORD": {".doc", ".docx"},
    "Documentos/EXCEL": {".xls", ".xlsx", ".csv"},
    "Imagenes/JPG": {".jpg", ".jpeg"},
    "Imagenes/PNG": {".png"},
    "Videos/MP4": {".mp4"},
    "Videos/AVI": {".avi"},
}


def obtener_categoria(extension):
    extension = extension.lower()
    for categoria, extensiones in CATEGORIAS.items():
        if extension in extensiones:
            return categoria
    return "Otros"


def organizar_carpeta(ruta_carpeta):
    carpeta = Path(ruta_carpeta)
    if not carpeta.exists() or not carpeta.is_dir():
        raise ValueError("La carpeta seleccionada no es valida.")

    movidos = 0
    for archivo in carpeta.iterdir():
        if not archivo.is_file():
            continue

        categoria = obtener_categoria(archivo.suffix)
        destino = carpeta / categoria
        destino.mkdir(parents=True, exist_ok=True)

        archivo_destino = destino / archivo.name
        contador = 1
        # Si ya existe un archivo con el mismo nombre, se conserva el anterior.
        while archivo_destino.exists():
            archivo_destino = destino / f"{archivo.stem}_{contador}{archivo.suffix}"
            contador += 1

        shutil.move(str(archivo), str(archivo_destino))
        movidos += 1

    return movidos
