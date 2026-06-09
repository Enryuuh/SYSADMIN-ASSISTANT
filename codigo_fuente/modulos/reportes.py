from datetime import datetime
from pathlib import Path
import csv

from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

from modulos.informacion_sistema import obtener_resumen_sistema
from modulos.monitor_procesos import listar_procesos


def _crear_nombre_reporte(ruta_destino, extension):
    destino = Path(ruta_destino)
    destino.mkdir(parents=True, exist_ok=True)
    return destino / f"reporte_sistema_{datetime.now().strftime('%Y%m%d_%H%M%S')}.{extension}"


def generar_reporte_txt(ruta_destino):
    archivo = _crear_nombre_reporte(ruta_destino, "txt")

    sistema = obtener_resumen_sistema()
    procesos = listar_procesos()[:25]

    with archivo.open("w", encoding="utf-8") as salida:
        salida.write("REPORTE DEL SISTEMA\n")
        salida.write(f"Fecha de generacion: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        salida.write("INFORMACION DEL SISTEMA\n")
        for dato, valor in sistema.items():
            salida.write(f"{dato}: {valor}\n")

        salida.write("\nPROCESOS ACTIVOS PRINCIPALES\n")
        for proceso in procesos:
            salida.write(
                f"PID: {proceso['pid']} | Nombre: {proceso['nombre']} | "
                f"CPU: {proceso['cpu']}% | Memoria: {proceso['memoria']}%\n"
            )

    return str(archivo)


def generar_reporte_csv(ruta_destino):
    archivo = _crear_nombre_reporte(ruta_destino, "csv")
    sistema = obtener_resumen_sistema()
    procesos = listar_procesos()[:25]

    with archivo.open("w", newline="", encoding="utf-8") as salida:
        escritor = csv.writer(salida)
        escritor.writerow(["Seccion", "Dato", "Valor"])
        escritor.writerow(["Reporte", "Fecha de generacion", datetime.now().strftime("%Y-%m-%d %H:%M:%S")])

        for dato, valor in sistema.items():
            escritor.writerow(["Sistema", dato, valor])

        escritor.writerow([])
        escritor.writerow(["Procesos", "PID", "Nombre", "CPU", "Memoria"])
        for proceso in procesos:
            escritor.writerow(
                ["Procesos", proceso["pid"], proceso["nombre"], f"{proceso['cpu']}%", f"{proceso['memoria']}%"]
            )

    return str(archivo)


def generar_reporte_pdf(ruta_destino):
    archivo = _crear_nombre_reporte(ruta_destino, "pdf")
    sistema = obtener_resumen_sistema()
    procesos = listar_procesos()[:20]

    # El PDF se mantiene sencillo para que sea facil de revisar en clase.
    documento = canvas.Canvas(str(archivo), pagesize=letter)
    ancho, alto = letter
    y = alto - 50

    documento.setFont("Helvetica-Bold", 16)
    documento.drawString(50, y, "REPORTE DEL SISTEMA")
    y -= 24

    documento.setFont("Helvetica", 10)
    documento.drawString(50, y, f"Fecha de generacion: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    y -= 28

    documento.setFont("Helvetica-Bold", 12)
    documento.drawString(50, y, "Informacion del sistema")
    y -= 18
    documento.setFont("Helvetica", 9)

    for dato, valor in sistema.items():
        if y < 70:
            documento.showPage()
            y = alto - 50
            documento.setFont("Helvetica", 9)
        texto = f"{dato}: {valor}"
        documento.drawString(50, y, texto[:110])
        y -= 14

    y -= 12
    documento.setFont("Helvetica-Bold", 12)
    documento.drawString(50, y, "Procesos activos principales")
    y -= 18
    documento.setFont("Helvetica", 8)

    for proceso in procesos:
        if y < 70:
            documento.showPage()
            y = alto - 50
            documento.setFont("Helvetica", 8)
        texto = (
            f"PID: {proceso['pid']} | Nombre: {proceso['nombre']} | "
            f"CPU: {proceso['cpu']}% | Memoria: {proceso['memoria']}%"
        )
        documento.drawString(50, y, texto[:130])
        y -= 12

    documento.save()
    return str(archivo)
