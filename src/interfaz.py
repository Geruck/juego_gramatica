import customtkinter as ctk
from tkinter import messagebox
from src.servicio_sonido import ServicioSonido # <--- Importamos el servicio

class VentanaJuego(ctk.CTk):
    def __init__(self, motor):
        super().__init__()
        self.motor = motor
        self.sonido = ServicioSonido() # <--- Inicializamos el servicio de sonido
        self.title("Gramática Pro: Edición Fútbol ⚽")
        self.geometry("600x500")
        
        # Contenedor principal para poder limpiar la pantalla fácilmente
        self.contenedor = ctk.CTkFrame(self, fg_color="transparent")
        self.contenedor.pack(expand=True, fill="both")
        
        self.mostrar_pantalla_inicio()

    def limpiar_pantalla(self):
        for widget in self.contenedor.winfo_children():
            widget.destroy()

    def mostrar_pantalla_inicio(self):
        self.limpiar_pantalla()
        
        # Título de bienvenida
        lbl_bienvenida = ctk.CTkLabel(
            self.contenedor, 
            text="¡BIENVENIDO A\nGRAMÁTICA PRO!", 
            font=("Arial", 32, "bold"),
            text_color="#FF00C3"
        )
        lbl_bienvenida.pack(pady=(50, 20))
        
        lbl_subtitulo = ctk.CTkLabel(
            self.contenedor, 
            text="Demuestra cuánto sabes de análisis sintáctico\ncon el mejor fútbol del mundo.", 
            font=("Arial", 16),
            wraplength=400
        )
        lbl_subtitulo.pack(pady=10)

        # Botón para empezar
        btn_jugar = ctk.CTkButton(
            self.contenedor, 
            text="¡EMPEZAR A JUGAR! ⚽", 
            command=self.iniciar_partida,
            width=250,
            height=60,
            font=("Arial", 18, "bold"),
            fg_color="#28a745",
            hover_color="#218838"
        )
        btn_jugar.pack(pady=40)

    def iniciar_partida(self):
        self.limpiar_pantalla()
        self.crear_interfaz_juego()
        self.siguiente_pregunta()

    def crear_interfaz_juego(self):
        # 1. Info Superior
        self.frame_top = ctk.CTkFrame(self.contenedor, fg_color="transparent")
        self.frame_top.pack(pady=10, fill="x", padx=20)
        
        self.lbl_puntos = ctk.CTkLabel(self.frame_top, text="", font=("Arial", 16))
        self.lbl_puntos.pack(side="left", padx=20)
        
        self.lbl_vidas = ctk.CTkLabel(self.frame_top, text="", font=("Arial", 16), text_color="red")
        self.lbl_vidas.pack(side="right", padx=20)

        # 2. Oración
        self.lbl_oracion = ctk.CTkLabel(self.contenedor, text="", font=("Arial", 22, "bold"), wraplength=500, text_color="#FFCC00")
        self.lbl_oracion.pack(pady=30)
        
        # 3. Pregunta
        self.lbl_tarea = ctk.CTkLabel(self.contenedor, text="", font=("Arial", 16, "italic"), text_color="grey")
        self.lbl_tarea.pack(pady=5)
        
        # 4. Botones
        self.frame_opciones = ctk.CTkFrame(self.contenedor, fg_color="transparent")
        self.frame_opciones.pack(pady=20, fill="both", expand=True) # Añadimos fill y expand para que se vea

    def siguiente_pregunta(self):
        for child in self.frame_opciones.winfo_children():
            child.destroy()
            
        pregunta = self.motor.obtener_pregunta_nueva()
        self.lbl_oracion.configure(text=pregunta['oracion'])
        self.lbl_tarea.configure(text=pregunta['pregunta'], text_color="grey")
        self.lbl_puntos.configure(text=f"Puntos: {self.motor.puntos} | Nivel: {self.motor.nivel}")
        self.lbl_vidas.configure(text=f"Vidas: {'❤️' * self.motor.vidas}")
        
        for opc in pregunta['options']:
            btn = ctk.CTkButton(self.frame_opciones, text=opc, command=lambda o=opc: self.responder(o),
                                width=250, height=45)
            btn.pack(pady=10)

    def responder(self, seleccion):
        acierto, sigue_vivo = self.motor.verificar(seleccion)
        self.lbl_vidas.configure(text=f"Vidas: {'❤️' * self.motor.vidas}")
        
        if acierto:
            self.sonido.reproducir("acierto")
            self.lbl_tarea.configure(text="¡Excelente gol! +10 puntos 🌟", text_color="green")
            self.after(1000, self.siguiente_pregunta)
        else:
            if sigue_vivo:
                self.sonido.reproducir("error")
                self.lbl_tarea.configure(text="¡Tarjeta amarilla! Perdiste una vida 💔", text_color="orange")
                self.after(1000, self.siguiente_pregunta)
            else:
                self.sonido.reproducir("fin") #<--- Sonido de Game Over
                messagebox.showinfo("Game Over", f"¡Tarjeta roja final! 🔴\nPuntos: {self.motor.puntos}")
                self.mostrar_pantalla_inicio() # En lugar de cerrar, vuelve al inicio