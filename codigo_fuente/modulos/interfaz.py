import tkinter as tk
from tkinter import ttk, filedialog, messagebox

from modulos.copias_seguridad import realizar_copia_seguridad
from modulos.informacion_sistema import obtener_resumen_sistema
from modulos.monitor_procesos import finalizar_proceso, listar_procesos
from modulos.organizador_archivos import organizar_carpeta
from modulos.programacion_tareas import ProgramadorTareas
from modulos.registro_actividad import registrar_actividad, RUTA_REGISTRO
from modulos.reportes import generar_reporte_csv, generar_reporte_pdf, generar_reporte_txt


class AplicacionSysadmin:
    def __init__(self, raiz):
        self.raiz = raiz
        self.raiz.title("SYSADMIN ASSISTANT")
        self.raiz.geometry("1050x650")
        self.raiz.minsize(900, 560)
        self.ruta_organizador = tk.StringVar()
        self.ruta_copia_origen = tk.StringVar()
        self.ruta_copia_destino = tk.StringVar(value="datos/copias_seguridad")
        self.ruta_reportes = tk.StringVar(value="datos/reportes")
        self.formato_reporte = tk.StringVar(value="PDF")
        self.tarea_programada = tk.StringVar(value="Reporte")
        self.intervalo_programado = tk.StringVar(value="5")
        self.programador = ProgramadorTareas()

        self._configurar_estilos()
        self._crear_interfaz()
        self._cargar_informacion_sistema()
        self._cargar_procesos()
        self._cargar_historial()

    def _configurar_estilos(self):
        self.raiz.configure(bg="#14181f")
        estilo = ttk.Style()
        estilo.theme_use("clam")
        estilo.configure("TFrame", background="#14181f")
        estilo.configure("TLabel", background="#14181f", foreground="#f1f5f9", font=("Segoe UI", 10))
        estilo.configure("Titulo.TLabel", font=("Segoe UI", 18, "bold"))
        estilo.configure("TButton", font=("Segoe UI", 10), padding=8)
        estilo.configure("TNotebook", background="#14181f", borderwidth=0)
        estilo.configure("TNotebook.Tab", padding=(14, 8), font=("Segoe UI", 10))
        estilo.configure("Treeview", background="#1f2937", foreground="#f8fafc", fieldbackground="#1f2937")
        estilo.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"))

    def _crear_interfaz(self):
        encabezado = ttk.Frame(self.raiz)
        encabezado.pack(fill="x", padx=18, pady=(16, 8))

        ttk.Label(encabezado, text="SYSADMIN ASSISTANT", style="Titulo.TLabel").pack(anchor="w")
        ttk.Label(
            encabezado,
            text="Automatizacion y monitoreo del sistema operativo con Python",
        ).pack(anchor="w", pady=(4, 0))

        self.pestanas = ttk.Notebook(self.raiz)
        self.pestanas.pack(fill="both", expand=True, padx=18, pady=12)

        self.pestana_sistema = ttk.Frame(self.pestanas)
        self.pestana_procesos = ttk.Frame(self.pestanas)
        self.pestana_archivos = ttk.Frame(self.pestanas)
        self.pestana_copias = ttk.Frame(self.pestanas)
        self.pestana_reportes = ttk.Frame(self.pestanas)
        self.pestana_programacion = ttk.Frame(self.pestanas)

        self.pestanas.add(self.pestana_sistema, text="Sistema")
        self.pestanas.add(self.pestana_procesos, text="Procesos")
        self.pestanas.add(self.pestana_archivos, text="Organizador")
        self.pestanas.add(self.pestana_copias, text="Copias")
        self.pestanas.add(self.pestana_reportes, text="Reportes")
        self.pestanas.add(self.pestana_programacion, text="Programacion")

        self._crear_pestana_sistema()
        self._crear_pestana_procesos()
        self._crear_pestana_organizador()
        self._crear_pestana_copias()
        self._crear_pestana_reportes()
        self._crear_pestana_programacion()

    def _crear_pestana_sistema(self):
        contenedor = ttk.Frame(self.pestana_sistema)
        contenedor.pack(fill="both", expand=True, padx=18, pady=18)

        ttk.Button(
            contenedor,
            text="Actualizar informacion",
            command=self._cargar_informacion_sistema,
        ).pack(anchor="w", pady=(0, 12))

        columnas = ("dato", "valor")
        self.tabla_sistema = ttk.Treeview(contenedor, columns=columnas, show="headings", height=18)
        self.tabla_sistema.heading("dato", text="Dato")
        self.tabla_sistema.heading("valor", text="Valor")
        self.tabla_sistema.column("dato", width=280, anchor="w")
        self.tabla_sistema.column("valor", width=520, anchor="w")
        self.tabla_sistema.pack(fill="both", expand=True)

    def _crear_pestana_procesos(self):
        contenedor = ttk.Frame(self.pestana_procesos)
        contenedor.pack(fill="both", expand=True, padx=18, pady=18)

        barra = ttk.Frame(contenedor)
        barra.pack(fill="x", pady=(0, 12))
        ttk.Label(barra, text="Buscar proceso:").pack(side="left")
        self.entrada_busqueda = ttk.Entry(barra, width=32)
        self.entrada_busqueda.pack(side="left", padx=8)
        ttk.Button(barra, text="Buscar", command=self._cargar_procesos).pack(side="left", padx=4)
        ttk.Button(barra, text="Actualizar", command=self._cargar_procesos).pack(side="left", padx=4)
        ttk.Button(barra, text="Finalizar seleccionado", command=self._finalizar_proceso_seleccionado).pack(side="left", padx=4)

        columnas = ("pid", "nombre", "cpu", "memoria")
        self.tabla_procesos = ttk.Treeview(contenedor, columns=columnas, show="headings", height=18)
        for columna, titulo, ancho in (
            ("pid", "PID", 90),
            ("nombre", "Nombre", 360),
            ("cpu", "CPU %", 100),
            ("memoria", "Memoria %", 120),
        ):
            self.tabla_procesos.heading(columna, text=titulo)
            self.tabla_procesos.column(columna, width=ancho, anchor="w")
        self.tabla_procesos.pack(fill="both", expand=True)

    def _crear_pestana_organizador(self):
        contenedor = ttk.Frame(self.pestana_archivos)
        contenedor.pack(fill="both", expand=True, padx=18, pady=18)
        self._crear_selector_carpeta(contenedor, "Carpeta a organizar:", self.ruta_organizador)
        ttk.Button(contenedor, text="Organizar archivos", command=self._organizar_archivos).pack(anchor="w", pady=12)
        self.progreso_organizador = ttk.Progressbar(contenedor, mode="indeterminate")
        self.progreso_organizador.pack(fill="x", pady=(0, 12))
        ttk.Label(contenedor, text="Clasifica documentos, imagenes, videos y otros archivos en subcarpetas.").pack(anchor="w")

    def _crear_pestana_copias(self):
        contenedor = ttk.Frame(self.pestana_copias)
        contenedor.pack(fill="both", expand=True, padx=18, pady=18)
        self._crear_selector_carpeta(contenedor, "Carpeta origen:", self.ruta_copia_origen)
        self._crear_selector_carpeta(contenedor, "Carpeta destino:", self.ruta_copia_destino)
        ttk.Button(contenedor, text="Realizar copia de seguridad", command=self._realizar_copia).pack(anchor="w", pady=12)
        self.progreso_copias = ttk.Progressbar(contenedor, mode="indeterminate")
        self.progreso_copias.pack(fill="x", pady=(0, 12))
        self.etiqueta_resultado_copia = ttk.Label(contenedor, text="")
        self.etiqueta_resultado_copia.pack(anchor="w")

    def _crear_pestana_reportes(self):
        contenedor = ttk.Frame(self.pestana_reportes)
        contenedor.pack(fill="both", expand=True, padx=18, pady=18)
        self._crear_selector_carpeta(contenedor, "Carpeta de reportes:", self.ruta_reportes)

        opciones = ttk.Frame(contenedor)
        opciones.pack(fill="x", pady=10)
        ttk.Label(opciones, text="Formato:").pack(side="left")
        ttk.Combobox(opciones, textvariable=self.formato_reporte, values=("PDF", "TXT", "CSV"), width=10, state="readonly").pack(side="left", padx=8)
        ttk.Button(opciones, text="Generar reporte", command=self._generar_reporte).pack(side="left", padx=4)

        self.progreso_reportes = ttk.Progressbar(contenedor, mode="indeterminate")
        self.progreso_reportes.pack(fill="x", pady=(0, 12))
        self.etiqueta_reporte = ttk.Label(contenedor, text="")
        self.etiqueta_reporte.pack(anchor="w")

    def _crear_pestana_programacion(self):
        contenedor = ttk.Frame(self.pestana_programacion)
        contenedor.pack(fill="both", expand=True, padx=18, pady=18)

        controles = ttk.Frame(contenedor)
        controles.pack(fill="x", pady=(0, 12))
        ttk.Label(controles, text="Tarea:").pack(side="left")
        ttk.Combobox(
            controles,
            textvariable=self.tarea_programada,
            values=("Reporte", "Organizar archivos", "Copia de seguridad"),
            width=20,
            state="readonly",
        ).pack(side="left", padx=8)
        ttk.Label(controles, text="Cada minutos:").pack(side="left", padx=(12, 0))
        ttk.Entry(controles, textvariable=self.intervalo_programado, width=8).pack(side="left", padx=8)
        ttk.Button(controles, text="Iniciar", command=self._iniciar_programacion).pack(side="left", padx=4)
        ttk.Button(controles, text="Detener", command=self._detener_programacion).pack(side="left", padx=4)

        self.etiqueta_programacion = ttk.Label(contenedor, text="No hay tareas programadas.")
        self.etiqueta_programacion.pack(anchor="w", pady=(0, 14))

        ttk.Label(contenedor, text="Historial de actividades").pack(anchor="w")
        self.texto_historial = tk.Text(contenedor, height=18, bg="#1f2937", fg="#f8fafc", insertbackground="#f8fafc")
        self.texto_historial.pack(fill="both", expand=True, pady=(8, 0))

    def _crear_selector_carpeta(self, contenedor, texto, variable):
        fila = ttk.Frame(contenedor)
        fila.pack(fill="x", pady=6)
        ttk.Label(fila, text=texto, width=22).pack(side="left")
        ttk.Entry(fila, textvariable=variable).pack(side="left", fill="x", expand=True, padx=8)
        ttk.Button(fila, text="Seleccionar", command=lambda: self._seleccionar_carpeta(variable)).pack(side="left")

    def _cargar_informacion_sistema(self):
        if not hasattr(self, "tabla_sistema"):
            return

        for item in self.tabla_sistema.get_children():
            self.tabla_sistema.delete(item)

        try:
            datos = obtener_resumen_sistema()
        except Exception as error:
            messagebox.showerror("Error", f"No se pudo obtener la informacion del sistema: {error}")
            return

        for dato, valor in datos.items():
            self.tabla_sistema.insert("", "end", values=(dato, valor))
        registrar_actividad("Se actualizo la informacion del sistema.")
        self._cargar_historial()

    def _seleccionar_carpeta(self, variable):
        carpeta = filedialog.askdirectory()
        if carpeta:
            variable.set(carpeta)

    def _cargar_procesos(self):
        if not hasattr(self, "tabla_procesos"):
            return
        for item in self.tabla_procesos.get_children():
            self.tabla_procesos.delete(item)
        filtro = self.entrada_busqueda.get() if hasattr(self, "entrada_busqueda") else ""
        for proceso in listar_procesos(filtro):
            self.tabla_procesos.insert(
                "",
                "end",
                values=(proceso["pid"], proceso["nombre"], proceso["cpu"], proceso["memoria"]),
            )

    def _finalizar_proceso_seleccionado(self):
        seleccion = self.tabla_procesos.selection()
        if not seleccion:
            messagebox.showwarning("Aviso", "Seleccione un proceso de la tabla.")
            return
        valores = self.tabla_procesos.item(seleccion[0], "values")
        pid, nombre = valores[0], valores[1]
        confirmar = messagebox.askyesno("Confirmar", f"Desea finalizar el proceso {nombre} con PID {pid}?")
        if not confirmar:
            return
        try:
            finalizar_proceso(pid)
            registrar_actividad(f"Se finalizo el proceso {nombre} con PID {pid}.")
            self._cargar_procesos()
            self._cargar_historial()
        except Exception as error:
            messagebox.showerror("Error", str(error))

    def _organizar_archivos(self):
        # El total se conoce mientras se recorren los archivos.
        try:
            self.progreso_organizador.start()
            self.raiz.update_idletasks()
            movidos = organizar_carpeta(self.ruta_organizador.get())
            registrar_actividad(f"Se organizaron {movidos} archivos en {self.ruta_organizador.get()}.")
            messagebox.showinfo("Organizador", f"Archivos organizados: {movidos}")
            self._cargar_historial()
        except Exception as error:
            messagebox.showerror("Error", str(error))
        finally:
            self.progreso_organizador.stop()

    def _realizar_copia(self):
        try:
            self.progreso_copias.start()
            self.raiz.update_idletasks()
            resultado = realizar_copia_seguridad(self.ruta_copia_origen.get(), self.ruta_copia_destino.get())
            texto = (
                f"Copia realizada el {resultado['fecha']} a las {resultado['hora']}. "
                f"Archivos copiados: {resultado['archivos_copiados']}."
            )
            self.etiqueta_resultado_copia.config(text=texto)
            registrar_actividad(f"{texto} Destino: {resultado['destino']}")
            self._cargar_historial()
            messagebox.showinfo("Copias de seguridad", texto)
        except Exception as error:
            messagebox.showerror("Error", str(error))
        finally:
            self.progreso_copias.stop()

    def _generar_reporte(self):
        try:
            self.progreso_reportes.start()
            self.raiz.update_idletasks()
            formato = self.formato_reporte.get()
            if formato == "PDF":
                archivo = generar_reporte_pdf(self.ruta_reportes.get())
            elif formato == "CSV":
                archivo = generar_reporte_csv(self.ruta_reportes.get())
            else:
                archivo = generar_reporte_txt(self.ruta_reportes.get())
            self.etiqueta_reporte.config(text=f"Reporte generado: {archivo}")
            registrar_actividad(f"Se genero reporte {formato}: {archivo}")
            self._cargar_historial()
            messagebox.showinfo("Reportes", f"Reporte generado:\n{archivo}")
        except Exception as error:
            messagebox.showerror("Error", str(error))
        finally:
            self.progreso_reportes.stop()

    def _iniciar_programacion(self):
        # Primero reviso que el intervalo tenga sentido.
        try:
            minutos = int(self.intervalo_programado.get())
            if minutos <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "El intervalo debe ser un numero entero mayor que cero.")
            return

        tarea = self.tarea_programada.get()
        self.programador.detener()
        self.programador.programar_cada_minutos(minutos, self._ejecutar_tarea_programada)
        mensaje = f"Tarea programada: {tarea} cada {minutos} minutos."
        self.etiqueta_programacion.config(text=mensaje)
        registrar_actividad(mensaje)
        self._cargar_historial()

    def _detener_programacion(self):
        self.programador.detener()
        self.etiqueta_programacion.config(text="No hay tareas programadas.")
        registrar_actividad("Se detuvo la automatizacion programada.")
        self._cargar_historial()

    def _ejecutar_tarea_programada(self):
        try:
            tarea = self.tarea_programada.get()
            if tarea == "Reporte":
                archivo = generar_reporte_pdf(self.ruta_reportes.get())
                registrar_actividad(f"Tarea automatica: reporte generado en {archivo}")
            elif tarea == "Organizar archivos":
                movidos = organizar_carpeta(self.ruta_organizador.get())
                registrar_actividad(f"Tarea automatica: se organizaron {movidos} archivos.")
            elif tarea == "Copia de seguridad":
                resultado = realizar_copia_seguridad(self.ruta_copia_origen.get(), self.ruta_copia_destino.get())
                registrar_actividad(f"Tarea automatica: copia con {resultado['archivos_copiados']} archivos.")
        except Exception as error:
            registrar_actividad(f"Error en tarea automatica: {error}")
        self.raiz.after(0, self._cargar_historial)

    def _cargar_historial(self):
        if not hasattr(self, "texto_historial"):
            return
        self.texto_historial.delete("1.0", tk.END)
        if RUTA_REGISTRO.exists():
            self.texto_historial.insert(tk.END, RUTA_REGISTRO.read_text(encoding="utf-8"))


def iniciar_aplicacion():
    raiz = tk.Tk()
    app = AplicacionSysadmin(raiz)
    raiz.mainloop()
