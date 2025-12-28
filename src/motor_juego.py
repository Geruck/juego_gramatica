import json
import random
import os

class MotorJuego:
    def __init__(self):
        self.puntos = 0
        self.nivel = 1
        self.vidas = 3  # Sistema de 3 corazones
        self.pregunta_actual = None
        self.datos = self._cargar_datos()

    def _cargar_datos(self):
        """Carga el banco de 40 oraciones desde el JSON."""
        ruta = os.path.join('data', 'preguntas.json')
        # Es vital el encoding utf-8 para las tildes del español
        with open(ruta, 'r', encoding='utf-8') as f:
            return json.load(f)

    def obtener_pregunta_nueva(self):
        """Selecciona una pregunta al azar según el nivel actual."""
        nivel_str = str(self.nivel)
        # Si el nivel no existe en el JSON (ej. nivel 4), vuelve al nivel 1 o el último disponible
        if nivel_str not in self.datos["es"]:
            nivel_str = "1"
            
        preguntas = self.datos["es"][nivel_str]["preguntas"]
        self.pregunta_actual = random.choice(preguntas)
        return self.pregunta_actual

    def verificar(self, seleccion):
        """
        Valida la respuesta y actualiza el estado del juego.
        Retorna: (es_correcta: bool, sigue_vivo: bool)
        """
        if seleccion == self.pregunta_actual['correcta']:
            self.puntos += 10
            # Progresión: cada 30 puntos sube de nivel
            self.nivel = (self.puntos // 30) + 1
            return True, True
        else:
            self.vidas -= 1
            sigue_vivo = self.vidas > 0
            return False, sigue_vivo