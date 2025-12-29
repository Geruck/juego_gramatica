import json
import random
import os

class MotorJuego:
    def __init__(self):
        self.puntos = 0
        self.nivel = 1
        self.vidas = 3  # <--- Esta es la línea que falta
        self.pregunta_actual = None
        self.datos = self._cargar_datos()

    def _cargar_datos(self):
        ruta = os.path.join('data', 'preguntas.json')
        with open(ruta, 'r', encoding='utf-8') as f:
            return json.load(f)

    def obtener_pregunta_nueva(self):
        nivel_str = str(self.nivel)
        if nivel_str not in self.datos["es"]:
            nivel_str = "1"
        preguntas = self.datos["es"][nivel_str]["preguntas"]
        self.pregunta_actual = random.choice(preguntas)
        return self.pregunta_actual

    def verificar(self, seleccion):
        """ Retorna (es_correcta, sigue_vivo) """
        if seleccion == self.pregunta_actual['correcta']:
            self.puntos += 10
            # Sube de nivel cada 40 puntos para que vea los 3 niveles
            self.nivel = (self.puntos // 40) + 1
            return True, True
        else:
            self.vidas -= 1
            return False, self.vidas > 0