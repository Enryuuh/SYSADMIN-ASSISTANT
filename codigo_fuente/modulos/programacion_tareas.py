import threading
import time

import schedule


class ProgramadorTareas:
    def __init__(self):
        self.activo = False
        self.hilo = None

    def iniciar(self):
        if self.activo:
            return

        self.activo = True
        self.hilo = threading.Thread(target=self._ejecutar, daemon=True)
        self.hilo.start()

    def detener(self):
        self.activo = False
        schedule.clear()

    def programar_cada_minutos(self, minutos, funcion):
        schedule.every(int(minutos)).minutes.do(funcion)
        self.iniciar()

    def _ejecutar(self):
        while self.activo:
            schedule.run_pending()
            time.sleep(1)
