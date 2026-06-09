import getpass
import os
import platform
import socket

import psutil


def _formatear_bytes(cantidad):
    unidades = ["B", "KB", "MB", "GB", "TB"]
    valor = float(cantidad)
    for unidad in unidades:
        if valor < 1024 or unidad == unidades[-1]:
            return f"{valor:.2f} {unidad}"
        valor /= 1024
    return f"{valor:.2f} TB"


def obtener_ip_local():
    try:
        nombre_equipo = socket.gethostname()
        return socket.gethostbyname(nombre_equipo)
    except OSError:
        return "No disponible"


def obtener_resumen_sistema():
    memoria = psutil.virtual_memory()
    disco = psutil.disk_usage("/")

    return {
        "Nombre del equipo": platform.node(),
        "Usuario actual": getpass.getuser(),
        "Directorio actual": os.getcwd(),
        "Sistema operativo": platform.system(),
        "Version del sistema operativo": platform.version(),
        "Arquitectura": platform.machine(),
        "Direccion IP": obtener_ip_local(),
        "Memoria RAM total": _formatear_bytes(memoria.total),
        "Memoria RAM utilizada": _formatear_bytes(memoria.used),
        "Memoria RAM libre": _formatear_bytes(memoria.available),
        "Uso del CPU": f"{psutil.cpu_percent(interval=0.5)}%",
        "Espacio total del disco": _formatear_bytes(disco.total),
        "Espacio utilizado": _formatear_bytes(disco.used),
        "Espacio libre": _formatear_bytes(disco.free),
    }
