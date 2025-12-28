from src.motor_juego import MotorJuego
from src.interfaz import VentanaJuego

if __name__ == "__main__":
    motor = MotorJuego()          # Creamos el cerebro
    app = VentanaJuego(motor)     # Se lo pasamos a la cara
    app.mainloop()