import customtkinter as ctk
from tkinter import messagebox

class VentanaJuego(ctk.CTk):
    def __init__(self, motor):
        super().__init__()
        self.motor = motor
        self.title("Gramática Pro - Español (MVC)")
        self.geometry("600x500")
        
        # 1. Información Superior: Vidas y Puntos
        self.frame_top = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_top.pack(pady=10, fill="x", padx=20)
        
        self.lbl_puntos = ctk.CTkLabel(self.frame_top, text=f"Puntos: {self.motor.puntos}", font=("Arial", 16))
        self.lbl_puntos.pack(side="left", padx=20)
        
        self.lbl_vidas = ctk.CTkLabel(self.frame_top, text=f"Vidas: {'❤️' * self.motor.vidas}", font=("Arial", 16), text_color="red")
        self.lbl_vidas.pack(side="right", padx=20)

        # 2. Área de la Oración
        self.lbl_oracion = ctk.CTkLabel(self, text="", font=("Arial", 22, "bold"), wraplength=500)
        self.lbl_oracion.pack(pady=30)
        
        # 3. Área de la Pregunta
        self.lbl_tarea = ctk.CTkLabel(self, text="", font=("Arial", 16, "italic"), text_color="grey")
        self.lbl_tarea.pack(pady=5)
        
        # 4. Contenedor de Botones de Respuesta
        self.frame_opciones = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_opciones.pack(pady=20)
        
        # Iniciamos la primera pregunta
        self.siguiente_pregunta()

    def siguiente_pregunta(self):
        # Limpiar botones anteriores
        for child in self.frame_opciones.winfo_children():
            child.destroy()
            
        pregunta = self.motor.obtener_pregunta_nueva()
        
        # Actualizar textos
        self.lbl_oracion.configure(text=pregunta['oracion'])
        self.lbl_tarea.configure(text=pregunta['pregunta'], text_color="grey")
        self.lbl_puntos.configure(text=f"Puntos: {self.motor.puntos} | Nivel: {self.motor.nivel}")
        
        # Crear botones para las opciones
        for opc in pregunta['options']:
            btn = ctk.CTkButton(
                self.frame_opciones, 
                text=opc, 
                command=lambda o=opc: self.responder(o),
                width=250, 
                height=45,
                font=("Arial", 14)
            )
            btn.pack(pady=10)

    def responder(self, seleccion):
        # El motor procesa la respuesta y nos dice si acertó y si sigue vivo
        acierto, sigue_vivo = self.motor.verificar(seleccion)
        
        # Actualizar corazones en pantalla inmediatamente
        self.lbl_vidas.configure(text=f"Vidas: {'❤️' * self.motor.vidas}")
        
        if acierto:
            self.lbl_tarea.configure(text="¡Excelente! +10 puntos 🌟", text_color="green")
            self.after(1000, self.siguiente_pregunta)
        else:
            if sigue_vivo:
                self.lbl_tarea.configure(text="¡Casi! Perdiste una vida 💔", text_color="orange")
                # Animación simple: esperar un poco antes de dar otra oportunidad
                self.after(1000, self.siguiente_pregunta)
            else:
                # Fin del juego
                self.lbl_vidas.configure(text="Vidas: 💀")
                messagebox.showinfo("Game Over", f"¡Se agotaron las vidas!\nPuntuación Final: {self.motor.puntos}")
                self.destroy() # Cierra la aplicación

if __name__ == "__main__":
    # Esta parte es solo por si ejecutas el archivo solo, 
    # pero recuerda que lo ideal es usar python main.py
    from src.motor_juego import MotorJuego
    m = MotorJuego()
    app = VentanaJuego(m)
    app.mainloop()