import json
import random
import os

class MotorJuego:
    def __init__(self):
        self.puntos = 0
        self.nivel = 1
        self.pregunta_actual = None
        self.datos = self._cargar_datos()

    def _cargar_datos(self):
        ruta = os.path.join('data', 'preguntas.json')
        # Usamos encoding 'utf-8' para que las tildes y la 'ñ' se vean bien
        with open(ruta, 'r', encoding='utf-8') as f:
            return json.load(f)

    def obtener_pregunta_nueva(self):
        # Evitamos que el juego se rompa si superamos los niveles existentes
        nivel_a_buscar = str(self.nivel) if str(self.nivel) in self.datos["es"] else "1"
        preguntas = self.datos["es"][nivel_a_buscar]["preguntas"]
        self.pregunta_actual = random.choice(preguntas)
        return self.pregunta_actual

    def verificar(self, seleccion):
        if seleccion == self.pregunta_actual['correcta']:
            self.puntos += 10
            # Cada 30 puntos subimos de nivel para que sea rápido de probar
            self.nivel = (self.puntos // 30) + 1
            return True
        return False