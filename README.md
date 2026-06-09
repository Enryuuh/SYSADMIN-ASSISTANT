# SYSADMIN ASSISTANT

Proyecto final de Sistemas Operativos desarrollado en Python.

## Descripcion

SYSADMIN ASSISTANT es una aplicacion de escritorio para automatizar tareas basicas de administracion del sistema operativo. Permite consultar informacion del equipo, monitorear procesos, organizar archivos, realizar copias de seguridad, generar reportes y programar tareas automaticas.

## Modulos principales

- Informacion del sistema: muestra datos del equipo, memoria, CPU, disco e IP.
- Monitor de procesos: lista procesos activos, permite buscar y finalizar procesos seleccionados.
- Organizador automatico de archivos: clasifica documentos, imagenes, videos y otros archivos.
- Sistema de copias de seguridad: copia una carpeta origen hacia una carpeta destino con fecha y hora.
- Generacion de reportes: crea reportes en PDF, TXT o CSV.
- Automatizacion programada: ejecuta reportes, organizacion o copias cada cierto intervalo.

## Funciones adicionales

- Tema oscuro.
- Barras de progreso durante tareas principales.
- Historial de actividades en `datos/registros/historial.txt`.

## Instalacion

```bash
pip install -r requirements.txt
```

## Ejecucion

```bash
python codigo_fuente/principal.py
```

## Estructura

```text
codigo_fuente/
  principal.py
  modulos/
datos/
  copias_seguridad/
  reportes/
  registros/
documentacion/
  capturas/
  informe/
```
