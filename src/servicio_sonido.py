import pygame
import os

class ServicioSonido:
    def __init__(self):
        # Inicializamos solo el mezclador de música de pygame
        pygame.mixer.init()
        self.sonidos = {}
        self._cargar_recursos()

    def _cargar_recursos(self):
        """Carga los archivos de audio desde la carpeta assets."""
        ruta_base = os.path.join("assets")
        
        # Diccionario con los nombres y archivos
        archivos = {
            "acierto": "acierto.wav",
            "error": "error.mp3",
            "fin": "game_over.mp3"
        }

        for nombre, archivo in archivos.items():
            ruta = os.path.join(ruta_base, archivo)
            if os.path.exists(ruta):
                self.sonidos[nombre] = pygame.mixer.Sound(ruta)
            else:
                print(f"Advertencia: No se encontró el sonido {ruta}")

    def reproducir(self, nombre_evento):
        """Reproduce el sonido asociado al evento."""
        if nombre_evento in self.sonidos:
            self.sonidos[nombre_evento].play()