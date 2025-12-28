import customtkinter as ctk

class VentanaJuego(ctk.CTk):
    def __init__(self, motor):
        super().__init__()
        self.motor = motor
        self.title("Gramática Pro - Español")
        self.geometry("600x450")
        
        # Etiqueta de puntos y nivel
        self.lbl_info = ctk.CTkLabel(self, text="", font=("Arial", 14))
        self.lbl_info.pack(pady=10)
        
        # Área de la oración
        self.lbl_oracion = ctk.CTkLabel(self, text="", font=("Arial", 22, "bold"), wraplength=500)
        self.lbl_oracion.pack(pady=20)
        
        # Área de la pregunta/tarea
        self.lbl_tarea = ctk.CTkLabel(self, text="", font=("Arial", 16, "italic"), text_color="#403C3C")
        self.lbl_tarea.pack(pady=5)
        
        # Contenedor de botones
        self.frame_opciones = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_opciones.pack(pady=20)
        
        self.siguiente_pregunta()

    def siguiente_pregunta(self):
        for child in self.frame_opciones.winfo_children():
            child.destroy()
            
        pregunta = self.motor.obtener_pregunta_nueva()
        self.lbl_info.configure(text=f"Puntos: {self.motor.puntos} | Nivel actual: {self.motor.nivel}")
        self.lbl_oracion.configure(text=pregunta['oracion'])
        self.lbl_tarea.configure(text=pregunta['pregunta'], text_color="grey")
        
        for opc in pregunta['options']:
            btn = ctk.CTkButton(self.frame_opciones, text=opc, 
                                command=lambda o=opc: self.responder(o),
                                width=200, height=40)
            btn.pack(pady=10)

    def responder(self, seleccion):
        if self.motor.verificar(seleccion):
            self.lbl_tarea.configure(text="¡Excelente! +10 puntos", text_color="green")
            self.after(1000, self.siguiente_pregunta)
        else:
            self.lbl_tarea.configure(text="Casi... ¡inténtalo de nuevo!", text_color="red")