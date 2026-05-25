import customtkinter as ctk
from tkinter import ttk, filedialog, messagebox
from datetime import datetime
from PIL import Image
from pyzbar.pyzbar import decode
from logica import validar_codigo_ean13
from historial import guardar_historial, cargar_historial, borrar_todo_el_historial
from errores import identificar_error

# Configuración del tema visual
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

class AplicacionEAN13(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("Sistema Inteligente de Verificación EAN-13")
        self.geometry("1100完整x820")
        self.geometry("1100x820")
        self.configure(fg_color="#F8F9FA")
        
        # --- ENCABEZADO ---
        self.titulo = ctk.CTkLabel(
            self, 
            text="Sistema Inteligente de Verificación EAN-13", 
            font=ctk.CTkFont(family="Helvetica", size=24, weight="bold")
        )
        self.titulo.pack(pady=(20, 2))
        
        self.subtitulo = ctk.CTkLabel(
            self, 
            text="Proyecto de Matemáticas Discretas - Validación Manual y por Imagen", 
            font=ctk.CTkFont(family="Helvetica", size=13),
            text_color="#6C757D"
        )
        self.subtitulo.pack(pady=(0, 20))
        
        # --- ZONA DE ENTRADA DE DATOS ---
        self.frame_entrada = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_entrada.pack(pady=10)
        
        self.lbl_ingreso = ctk.CTkLabel(
            self.frame_entrada, 
            text="Código EAN-13:", 
            font=ctk.CTkFont(family="Helvetica", size=14)
        )
        self.lbl_ingreso.pack(side="left", padx=5)
        
        self.entry_codigo = ctk.CTkEntry(
            self.frame_entrada, 
            width=220, 
            height=35,
            placeholder_text="Manual o desde Imagen...",
            font=ctk.CTkFont(family="Helvetica", size=14)
        )
        self.entry_codigo.pack(side="left", padx=5)
        
        # Botón Validar (Manual)
        self.btn_validar = ctk.CTkButton(
            self.frame_entrada, 
            text="Validar Manual", 
            command=self.validar_codigo,
            fg_color="#2B8A3E",
            hover_color="#237032",
            font=ctk.CTkFont(family="Helvetica", size=13, weight="bold"),
            height=35
        )
        self.btn_validar.pack(side="left", padx=5)
        
        # Botón Cargar Imagen
        self.btn_imagen = ctk.CTkButton(
            self.frame_entrada, 
            text="📷 Cargar Imagen", 
            command=self.procesar_imagen_codigo,
            fg_color="#D9480F",
            hover_color="#B83A06",
            font=ctk.CTkFont(family="Helvetica", size=13, weight="bold"),
            height=35
        )
        self.btn_imagen.pack(side="left", padx=5)
        
        # Botón Limpiar Campos
        self.btn_limpiar = ctk.CTkButton(
            self.frame_entrada, 
            text="Limpiar", 
            command=self.limpiar,
            fg_color="#1C7ED6",
            hover_color="#1965A3",
            font=ctk.CTkFont(family="Helvetica", size=13, weight="bold"),
            height=35
        )
        self.btn_limpiar.pack(side="left", padx=5)
        
        # --- PANEL CENTRAL: RESULTADO Y PASOS ---
        self.frame_resultado = ctk.CTkFrame(self, fg_color="#FFFFFF", corner_radius=12, border_width=1, border_color="#E9ECEF")
        self.frame_resultado.pack(fill="both", expand=True, padx=30, pady=15)
        
        self.label_resultado = ctk.CTkLabel(
            self.frame_resultado, 
            text="ESPERANDO CÓDIGO (INGRESE MANUAL O CARGUE UNA IMAGEN)...", 
            font=ctk.CTkFont(family="Helvetica", size=15, weight="bold"),
            text_color="#495057"
        )
        self.label_resultado.pack(pady=(15, 5))
        
        self.texto_pasos = ctk.CTkTextbox(
            self.frame_resultado, 
            font=ctk.CTkFont(family="Consolas", size=12),
            fg_color="#F1F3F5",
            text_color="#212529",
            corner_radius=8
        )
        self.texto_pasos.pack(fill="both", expand=True, padx=20, pady=(5, 15))
        
        # --- SECCIÓN DEL HISTORIAL ---
        self.frame_lbl_historial = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_lbl_historial.pack(fill="x", padx=30, pady=(10, 5))
        
        self.lbl_historial = ctk.CTkLabel(
            self.frame_lbl_historial, 
            text="Historial de Validaciones Recientes", 
            font=ctk.CTkFont(family="Helvetica", size=16, weight="bold")
        )
        self.lbl_historial.pack(side="left")
        
        # ¡NUEVO BOTÓN! Borrar Historial
        self.btn_borrar_historial = ctk.CTkButton(
            self.frame_lbl_historial,
            text="🗑 Borrar Historial",
            command=self.vaciar_historial,
            fg_color="#C92A2A",
            hover_color="#A61E1E",
            font=ctk.CTkFont(family="Helvetica", size=12, weight="bold"),
            height=28,
            width=130
        )
        self.btn_borrar_historial.pack(side="right")
        
        self.frame_tabla = ctk.CTkFrame(self, fg_color="#FFFFFF", corner_radius=12, border_width=1, border_color="#E9ECEF")
        self.frame_tabla.pack(fill="x", padx=30, pady=(0, 25))
        
        estilo = ttk.Style()
        estilo.theme_use("clam")
        estilo.configure(
            "Treeview", 
            background="#FFFFFF", 
            fieldbackground="#FFFFFF", 
            rowheight=26,
            font=("Helvetica", 10)
        )
        estilo.configure(
            "Treeview.Heading", 
            background="#E9ECEF", 
            bordercolor="#E9ECEF",
            font=("Helvetica", 10, "bold")
        )
        estilo.map("Treeview", background=[("selected", "#D0EBFF")], foreground=[("selected", "#000000")])
        
        columnas = ("fecha", "codigo", "resultado", "error")
        self.tabla = ttk.Treeview(self.frame_tabla, columns=columnas, show="headings", height=5)
        
        self.tabla.heading("fecha", text="Fecha de Consulta")
        self.tabla.heading("codigo", text="Código Evaluado")
        self.tabla.heading("resultado", text="Veredicto")
        self.tabla.heading("error", text="Detalle de Consistencia")
        
        self.tabla.column("fecha", width=180, anchor="center")
        self.tabla.column("codigo", width=200, anchor="center")
        self.tabla.column("resultado", width=120, anchor="center")
        self.tabla.column("error", width=350, anchor="w")
        self.tabla.pack(fill="x", padx=15, pady=15)
        
        self.cargar_historial_tabla()

    def validar_codigo(self):
        codigo = self.entry_codigo.get().strip()
        valido, explicacion = validar_codigo_ean13(codigo)
        tipo_error = identificar_error(codigo, valido)
        
        self.texto_pasos.delete("1.0", "end")
        self.texto_pasos.insert("1.0", explicacion)
        
        if valido:
            self.label_resultado.configure(text="✔ CÓDIGO VÁLIDO", text_color="#2B8A3E")
            resultado = "VÁLIDO"
        else:
            self.label_resultado.configure(text="✘ CÓDIGO INVÁLIDO O INCONSISTENTE", text_color="#C92A2A")
            resultado = "INVÁLIDO"
            
        fecha = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        guardar_historial(fecha, codigo, resultado, tipo_error)
        
        self.tabla.delete(*self.tabla.get_children())
        self.cargar_historial_tabla()

    def procesar_imagen_codigo(self):
        ruta_archivo = filedialog.askopenfilename(
            title="Seleccionar imagen del código de barras",
            filetypes=[("Imágenes", "*.png *.jpg *.jpeg *.bmp *.gif")]
        )
        
        if not ruta_archivo:
            return
            
        try:
            imagen = Image.open(ruta_archivo)
            codigos_detectados = decode(imagen)
            
            if len(codigos_detectados) == 0:
                self.texto_pasos.delete("1.0", "end")
                self.texto_pasos.insert("1.0", "Error: No se pudo detectar ningún código de barras legible en la imagen.\nIntente con una foto más nítida o con mejor iluminación.")
                self.label_resultado.configure(text="✘ LECTURA FALLIDA", text_color="#C92A2A")
                return

            datos_codigo = codigos_detectados[0].data.decode("utf-8")
            tipo_codigo = codigos_detectados[0].type
            
            self.entry_codigo.delete(0, "end")
            self.entry_codigo.insert(0, datos_codigo)
            
            self.validar_codigo()
            
            info_escaneo = f"--- ESCANEO ÓPTICO EXITOSO ---\nTipo de código detectado: {tipo_codigo}\nNúmeros decodificados: {datos_codigo}\n---------------------------------\n\n"
            contenido_actual = self.texto_pasos.get("1.0", "end")
            self.texto_pasos.delete("1.0", "end")
            self.texto_pasos.insert("1.0", info_escaneo + contenido_actual)

        except Exception as e:
            self.texto_pasos.delete("1.0", "end")
            self.texto_pasos.insert("1.0", f"Error crítico al procesar el archivo: {str(e)}")
            self.label_resultado.configure(text="✘ ERROR DE PROCESAMIENTO", text_color="#C92A2A")

    # NUEVA FUNCIÓN: Lógica para vaciar el historial tanto en la UI como en el JSON
    def vaciar_historial(self):
        confirmacion = messagebox.askyesno(
            "Confirmar acción", 
            "¿Está seguro de que desea eliminar permanentemente todo el historial de consultas?"
        )
        if confirmacion:
            borrar_todo_el_historial()  # Llama a la función de historial.py
            self.tabla.delete(*self.tabla.get_children())  # Limpia la tabla visualmente
            messagebox.showinfo("Historial limpio", "El historial ha sido eliminado con éxito.")

    def limpiar(self):
        self.entry_codigo.delete(0, "end")
        self.texto_pasos.delete("1.0", "end")
        self.label_resultado.configure(text="ESPERANDO CÓDIGO (INGRESE MANUAL O CARGUE UNA IMAGEN)...", text_color="#495057")

    def cargar_historial_tabla(self):
        historial = cargar_historial()
        for item in historial:
            self.tabla.insert(
                "",
                "end",
                values=(item["fecha"], item["codigo"], item["resultado"], item["error"])
            )

if __name__ == "__main__":
    app = AplicacionEAN13()
    app.mainloop()