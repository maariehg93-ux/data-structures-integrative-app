import tkinter as tk
from tkinter import messagebox
from datetime import datetime
import importlib.util
import os


# Funcion auxiliar para cargar cada proyecto por su nombre de archivo
def cargar_proyecto(nombre_archivo):
    ruta_carpeta = os.path.dirname(os.path.abspath(__file__))
    ruta_archivo = os.path.join(ruta_carpeta, nombre_archivo)
    spec = importlib.util.spec_from_file_location(nombre_archivo[:-3], ruta_archivo)
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


# Cargamos las tres aplicaciones individuales ya ajustadas sin login previo
app_fase2 = cargar_proyecto("APP MARYLUZ.py")
app_fase3 = cargar_proyecto("main.py")
app_fase4 = cargar_proyecto("Fase4MaryluzHerreraGómez.py")


class EvaluacionFinalApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Evaluación final - Estructura de Datos")
        self.root.resizable(False, False)

        # Configuracion visual de la interfaz
        self.bg_principal = "#FAF4F4"
        self.bg_tarjeta = "#FFFFFF"
        self.txt_principal = "#5E548E"
        self.txt_secundario = "#8E7CA6"
        self.btn_primario = "#D86B9D"
        self.btn_hover = "#C2598A"
        self.btn_secundario = "#E4C1F9"
        self.borde_tarjeta = "#E5989B"

        self.root.configure(bg=self.bg_principal)
        self.crear_pantalla_acceso()

    def crear_pantalla_acceso(self):
        # Ajustamos el tamano exacto para la pantalla de inicio de sesion
        self.root.geometry("560x485")
        self.frame_login = tk.Frame(self.root, bg=self.bg_principal)
        self.frame_login.pack(fill="both", expand=True, padx=30, pady=20)

        tk.Label(
            self.frame_login,
            text="Evaluación final",
            font=("Century Gothic", 21, "bold"),
            bg=self.bg_principal,
            fg=self.txt_principal,
        ).pack(pady=(5, 2))

        tk.Label(
            self.frame_login,
            text="Defensa Integral de Soluciones — Curso Estructura de Datos",
            font=("Century Gothic", 9, "italic"),
            bg=self.bg_principal,
            fg=self.txt_secundario,
        ).pack(pady=(0, 14))

        # Tarjeta con los datos de la estudiante
        tarjeta_info = tk.Frame(
            self.frame_login,
            bg=self.bg_tarjeta,
            highlightbackground=self.borde_tarjeta,
            highlightthickness=1,
            padx=18,
            pady=12,
        )
        tarjeta_info.pack(fill="x")

        filas_info = [
            ("Aplicación:", "Evaluación final"),
            ("Estudiante:", "Maryluz Herrera Gómez"),
            ("Programa:", "Ing. en Inteligencia Artificial y Ciencia de Datos"),
            ("Curso:", "Estructura de Datos — Código 301305"),
            ("Fecha:", datetime.now().strftime("%d/%m/%Y")),
        ]

        for etiqueta, valor in filas_info:
            fila = tk.Frame(tarjeta_info, bg=self.bg_tarjeta)
            fila.pack(fill="x", pady=3)
            tk.Label(
                fila,
                text=etiqueta,
                font=("Century Gothic", 9, "bold"),
                bg=self.bg_tarjeta,
                fg=self.txt_secundario,
                width=11,
                anchor="w",
            ).pack(side="left")
            tk.Label(
                fila,
                text=valor,
                font=("Century Gothic", 9, "bold"),
                bg=self.bg_tarjeta,
                fg=self.txt_principal,
                anchor="w",
                wraplength=360,
                justify="left",
            ).pack(side="left", fill="x", expand=True)

        # Seccion para digitar la contrasena generica
        tk.Label(
            self.frame_login,
            text="Ingrese la contraseña de acceso:",
            font=("Century Gothic", 10, "bold"),
            bg=self.bg_principal,
            fg=self.txt_principal,
        ).pack(pady=(18, 5))

        self.caja_clave = tk.Entry(
            self.frame_login,
            show="*",
            font=("Century Gothic", 13, "bold"),
            justify="center",
            bg=self.bg_tarjeta,
            fg=self.txt_principal,
            highlightbackground=self.borde_tarjeta,
            highlightthickness=1,
            bd=0,
            width=22,
        )
        self.caja_clave.pack(pady=3, ipady=6)
        self.caja_clave.focus()
        self.caja_clave.bind("<Return>", lambda event: self.validar_acceso())

        tk.Label(
            self.frame_login,
            text="* Contraseña enmascarada",
            font=("Century Gothic", 8),
            bg=self.bg_principal,
            fg=self.txt_secundario,
        ).pack(pady=(2, 14))

        # Botones de ingreso y salida
        frame_botones = tk.Frame(self.frame_login, bg=self.bg_principal)
        frame_botones.pack()

        tk.Button(
            frame_botones,
            text="Ingresar",
            font=("Century Gothic", 10, "bold"),
            bg=self.btn_primario,
            fg="white",
            activebackground=self.btn_hover,
            activeforeground="white",
            bd=0,
            cursor="hand2",
            width=14,
            command=self.validar_acceso,
        ).pack(side="left", padx=10, ipady=6)

        tk.Button(
            frame_botones,
            text="Salir",
            font=("Century Gothic", 10, "bold"),
            bg=self.btn_secundario,
            fg=self.txt_principal,
            bd=0,
            cursor="hand2",
            width=14,
            command=self.salir_sistema,
        ).pack(side="left", padx=10, ipady=6)

    def validar_acceso(self):
        # Verificamos la clave generica requerida
        if self.caja_clave.get() == "FINAL":
            self.frame_login.destroy()
            self.crear_menu_fases()
        else:
            messagebox.showerror("Acceso denegado", "Contraseña incorrecta. Verifique e intente nuevamente.")
            self.caja_clave.delete(0, tk.END)

    def crear_menu_fases(self):
        # Redimensionamos la ventana para que se ajuste exactamente al contenido del menu
        self.root.title("Evaluación final — Menú de Fases")
        self.root.geometry("560x430")

        self.frame_menu = tk.Frame(self.root, bg=self.bg_principal)
        self.frame_menu.pack(fill="both", expand=True, padx=32, pady=18)

        tk.Label(
            self.frame_menu,
            text="Evaluación final",
            font=("Century Gothic", 20, "bold"),
            bg=self.bg_principal,
            fg=self.txt_principal,
        ).pack(pady=(2, 2))

        tk.Label(
            self.frame_menu,
            text="Maryluz Herrera Gómez — Estructura de Datos (301305)",
            font=("Century Gothic", 9, "bold"),
            bg=self.bg_principal,
            fg=self.txt_secundario,
        ).pack(pady=(0, 14))

        # Contenedor compacto para los botones de cada fase
        tarjeta_fases = tk.Frame(
            self.frame_menu,
            bg=self.bg_tarjeta,
            highlightbackground=self.borde_tarjeta,
            highlightthickness=1,
            padx=22,
            pady=16,
        )
        tarjeta_fases.pack(fill="x")

        tk.Label(
            tarjeta_fases,
            text="Seleccione la fase que desea ejecutar:",
            font=("Century Gothic", 10, "bold"),
            bg=self.bg_tarjeta,
            fg=self.txt_principal,
        ).pack(anchor="w", pady=(0, 8))

        fases = [
            (
                "Fase 2 — Sabor y Sazón (Abstracción y Clases)",
                lambda: app_fase2.abrir_fase2(self.root),
            ),
            (
                "Fase 3 — Caja Compensándote (Pila, Cola y Lista)",
                lambda: app_fase3.abrir_fase3(self.root),
            ),
            (
                "Fase 4 — BST Explorer (Árbol Binario de Búsqueda)",
                lambda: app_fase4.abrir_fase4(self.root),
            ),
        ]

        for titulo_fase, comando_fase in fases:
            tk.Button(
                tarjeta_fases,
                text=titulo_fase,
                font=("Century Gothic", 10, "bold"),
                bg=self.btn_primario,
                fg="white",
                activebackground=self.btn_hover,
                activeforeground="white",
                bd=0,
                cursor="hand2",
                anchor="w",
                padx=16,
                command=comando_fase,
            ).pack(fill="x", pady=6, ipady=8)

        tk.Frame(tarjeta_fases, bg=self.borde_tarjeta, height=1).pack(fill="x", pady=12)

        tk.Button(
            tarjeta_fases,
            text="Salir de la aplicación",
            font=("Century Gothic", 10, "bold"),
            bg=self.btn_secundario,
            fg=self.txt_principal,
            bd=0,
            cursor="hand2",
            command=self.salir_sistema,
        ).pack(fill="x", ipady=8)

        tk.Label(
            self.frame_menu,
            text="UNAD • Escuela de Ciencias Básicas, Tecnología e Ingeniería (ECBTI)",
            font=("Century Gothic", 8),
            bg=self.bg_principal,
            fg=self.txt_secundario,
        ).pack(pady=(10, 0))

    def salir_sistema(self):
        if messagebox.askyesno("Confirmar salida", "¿Está segura que desea salir de Evaluación final?"):
            self.root.destroy()


if __name__ == "__main__":
    ventana_raiz = tk.Tk()
    app = EvaluacionFinalApp(ventana_raiz)
    ventana_raiz.mainloop()