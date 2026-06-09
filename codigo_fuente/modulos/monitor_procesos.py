import psutil


PROCESOS_PROTEGIDOS = {
    "system",
    "registry",
    "smss.exe",
    "csrss.exe",
    "wininit.exe",
    "services.exe",
    "lsass.exe",
    "svchost.exe",
    "explorer.exe",
}


def listar_procesos(filtro=""):
    filtro = filtro.lower().strip()
    procesos = []

    for proceso in psutil.process_iter(["pid", "name", "cpu_percent", "memory_percent"]):
        try:
            info = proceso.info
            nombre = info.get("name") or "Sin nombre"

            if filtro and filtro not in nombre.lower():
                continue

            procesos.append(
                {
                    "pid": info.get("pid"),
                    "nombre": nombre,
                    "cpu": round(info.get("cpu_percent") or 0, 2),
                    "memoria": round(info.get("memory_percent") or 0, 2),
                }
            )
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    return sorted(procesos, key=lambda item: item["memoria"], reverse=True)


def finalizar_proceso(pid):
    proceso = psutil.Process(int(pid))
    nombre = (proceso.name() or "").lower()

    # Evita cerrar procesos delicados del sistema por accidente.
    if nombre in PROCESOS_PROTEGIDOS:
        raise PermissionError("El proceso seleccionado esta protegido para evitar fallos del sistema.")

    proceso.terminate()
    return True
