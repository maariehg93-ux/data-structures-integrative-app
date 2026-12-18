import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime


# Clase para guardar registros en memoria
class GestionClientes:
    def __init__(self):
        # Lista donde se almacenan los datos de los clientes registrados
        self.lista_clientes = []

    def agregar_cliente(self, datos_cliente):
        # Agregamos el cliente nuevo a la lista
        self.lista_clientes.append(datos_cliente)
        print(f"Registro guardado: {datos_cliente['nombre']}. Total: {len(self.lista_clientes)}")


# Objeto global para gestionar los clientes
gestor = GestionClientes()


# Ventana principal de la Fase 2 (sin login previo para integracion en Fase 5)
def abrir_fase2(ventana_padre=None):
    ventana_registro = tk.Toplevel(ventana_padre) if ventana_padre else tk.Tk()
    ventana_registro.title("Sabor y Sazón - Registro de Clientes")
    ventana_registro.geometry("600x550")
    ventana_registro.config(bg="#FFF3E0")

    def actualizar_costo(event=None):
        menu_seleccionado = combo_menu.get()
        precios = {
            "Menú ejecutivo": "$ 35.000",
            "Menú Vegetariano": "$ 28.000",
            "Menú degustación": "$ 75.000",
            "Menú infantil": "$ 20.000",
            "Menú gourmet": "$95.000",
        }

        caja_costo.config(state="normal")
        caja_costo.delete(0, tk.END)
        if menu_seleccionado in precios:
            caja_costo.insert(0, precios[menu_seleccionado])
        caja_costo.config(state="readonly")

    def generar_reporte():
        if not caja_nombre.get() or not caja_sesiones.get() or not combo_menu.get():
            messagebox.showwarning(
                "Faltan datos",
                "Por favor llene todos los campos obligatorios (*) antes de calcular.",
            )
            return

        try:
            sesiones = int(caja_sesiones.get())
            costo_texto = caja_costo.get().replace("$", "").replace(".", "").replace(" ", "").replace(",", "").strip()
            costo_numero = int(costo_texto)
            total = sesiones * costo_numero
            total_formateado = f"$ {total:,}".replace(",", ".")

            # Ventana emergente con el reporte de factura
            ventana_reporte = tk.Toplevel(ventana_registro)
            ventana_reporte.title("Reporte - Sabor y Sazón")
            ventana_reporte.geometry("400x450")
            ventana_reporte.config(bg="#FFF3E0")

            tk.Label(
                ventana_reporte,
                text="Reporte de Factura",
                font=("Helvetica", 16, "bold"),
                bg="#F02FB9",
                fg="white",
            ).pack(pady=10, fill="x")

            frame_info = tk.Frame(ventana_reporte, bg="#FFF3E0")
            frame_info.pack(pady=20, padx=30, fill="both", expand=True)

            color_txt = "#5D4037"
            fuente_rep = ("Helvetica", 11)

            tk.Label(frame_info, text=f"Nombre: {caja_nombre.get()}", font=fuente_rep, fg=color_txt, bg="#FFF3E0").pack(anchor="w", pady=2)
            tk.Label(frame_info, text=f"Identificación: {caja_id.get()} | Género: {var_genero.get()}", font=fuente_rep, fg=color_txt, bg="#FFF3E0").pack(anchor="w", pady=2)
            tk.Label(frame_info, text="-" * 40, bg="#FFF3E0", fg=color_txt).pack(pady=10)
            tk.Label(frame_info, text=f"Tipo de Menú: {combo_menu.get()}", font=fuente_rep, fg=color_txt, bg="#FFF3E0").pack(anchor="w", pady=2)
            tk.Label(frame_info, text=f"Sesiones Tomadas: {sesiones}", font=fuente_rep, fg=color_txt, bg="#FFF3E0").pack(anchor="w", pady=2)
            tk.Label(frame_info, text=f"Costo por Sesión: {caja_costo.get()}", font=fuente_rep, fg=color_txt, bg="#FFF3E0").pack(anchor="w", pady=2)
            tk.Label(frame_info, text=f"Fecha: {caja_fecha.get()}", font=fuente_rep, fg=color_txt, bg="#FFF3E0").pack(anchor="w", pady=2)
            tk.Label(frame_info, text="-" * 40, bg="#FFF3E0", fg=color_txt).pack(pady=10)
            tk.Label(frame_info, text="Costo Total del Servicio:", font=("Helvetica", 12, "bold"), fg=color_txt, bg="#FFF3E0").pack(anchor="w")
            tk.Label(frame_info, text=total_formateado, font=("Helvetica", 18, "bold"), fg="#27AE60", bg="#FFF3E0").pack(pady=5)
            tk.Button(ventana_reporte, text="Cerrar Reporte", font=fuente_rep, bg="#338CE4", fg="white", command=ventana_reporte.destroy, width=15).pack(pady=10)

        except ValueError:
            messagebox.showerror("Error", "El número de sesiones debe ser un número entero válido (ej. 3).")

    def salir_app():
        if messagebox.askyesno("Confirmar Salida", "¿Está seguro que desea cerrar Sabor y Sazón?"):
            ventana_registro.destroy()

    def guardar_registro():
        # Validacion de campos obligatorios antes de almacenar
        if not caja_id.get() or not caja_nombre.get() or not caja_sesiones.get() or not combo_menu.get():
            messagebox.showwarning("Faltan datos", "Por favor llene todos los campos obligatorios (*) para guardar.")
            return

        try:
            nuevo_registro = {
                "identificacion": caja_id.get(),
                "nombre": caja_nombre.get(),
                "genero": var_genero.get(),
                "menu": combo_menu.get(),
                "costo_sesion": caja_costo.get(),
                "sesiones": int(caja_sesiones.get()),
                "fecha": caja_fecha.get()
            }

            gestor.agregar_cliente(nuevo_registro)
            messagebox.showinfo("Éxito", "El registro ha sido guardado correctamente.")

            # Limpieza de cajas tras guardar
            caja_id.delete(0, tk.END)
            caja_nombre.delete(0, tk.END)
            caja_sesiones.delete(0, tk.END)
            combo_menu.set('')

            caja_costo.config(state="normal")
            caja_costo.delete(0, tk.END)
            caja_costo.config(state="readonly")

        except ValueError:
            messagebox.showerror("Error", "El número de sesiones debe ser numérico.")

    # Configuracion de fuentes y estilos
    fuente_titulo = ("Helvetica", 16, "bold")
    fuente_label = ("Helvetica", 11)
    fuente_input = ("Helvetica", 11)
    color_fondo = "#FFF3E0"
    color_texto = "#5D4037"

    tk.Label(
        ventana_registro,
        text="Sabor y Sazón - Registro de Clientes",
        font=fuente_titulo,
        fg="white",
        bg="#F02FB9",
    ).pack(fill="x", pady=15)

    frame_form = tk.Frame(ventana_registro, bg=color_fondo)
    frame_form.pack(pady=20)

    tk.Label(frame_form, text="Identificación*", font=fuente_label, bg=color_fondo, fg=color_texto).grid(row=0, column=0, sticky="w", pady=10, padx=10)
    caja_id = tk.Entry(frame_form, font=fuente_input, width=30)
    caja_id.grid(row=0, column=1, pady=10, padx=10)

    tk.Label(frame_form, text="Nombre Completo*", font=fuente_label, bg=color_fondo, fg=color_texto).grid(row=1, column=0, sticky="w", pady=10, padx=10)
    caja_nombre = tk.Entry(frame_form, font=fuente_input, width=30)
    caja_nombre.grid(row=1, column=1, pady=10, padx=10)

    tk.Label(frame_form, text="Género*", font=fuente_label, bg=color_fondo, fg=color_texto).grid(row=2, column=0, sticky="w", pady=10, padx=10)
    frame_genero = tk.Frame(frame_form, bg=color_fondo)
    frame_genero.grid(row=2, column=1, pady=10, padx=10)
    var_genero = tk.StringVar(master=ventana_registro, value="Masculino")
    tk.Radiobutton(frame_genero, text="Masculino", variable=var_genero, value="Masculino", font=fuente_label, bg=color_fondo, fg=color_texto).pack(side="left")
    tk.Radiobutton(frame_genero, text="Femenino", variable=var_genero, value="Femenino", font=fuente_label, bg=color_fondo, fg=color_texto).pack(side="left")

    tk.Label(frame_form, text="Tipo de Menú*", font=fuente_label, bg=color_fondo, fg=color_texto).grid(row=3, column=0, sticky="w", pady=10, padx=10)
    opciones_menu = ["Menú ejecutivo", "Menú Vegetariano", "Menú degustación", "Menú infantil", "Menú gourmet"]
    combo_menu = ttk.Combobox(frame_form, values=opciones_menu, font=fuente_input, state="readonly", width=28)
    combo_menu.grid(row=3, column=1, pady=10, padx=10)
    combo_menu.bind("<<ComboboxSelected>>", actualizar_costo)

    tk.Label(frame_form, text="Costo por sesión*", font=fuente_label, bg=color_fondo, fg=color_texto).grid(row=4, column=0, sticky="w", pady=10, padx=10)
    caja_costo = tk.Entry(frame_form, font=fuente_input, width=30, state="readonly")
    caja_costo.grid(row=4, column=1, pady=10, padx=10)

    tk.Label(frame_form, text="Número de sesiones*", font=fuente_label, bg=color_fondo, fg=color_texto).grid(row=5, column=0, sticky="w", pady=10, padx=10)
    caja_sesiones = tk.Entry(frame_form, font=fuente_input, width=30)
    caja_sesiones.grid(row=5, column=1, pady=10, padx=10)

    tk.Label(frame_form, text="Fecha de registro*", font=fuente_label, bg=color_fondo, fg=color_texto).grid(row=6, column=0, sticky="w", pady=10, padx=10)
    fecha_actual = datetime.now().strftime("%Y-%m-%d")
    caja_fecha = tk.Entry(frame_form, font=fuente_input, width=30)
    caja_fecha.grid(row=6, column=1, pady=10, padx=10)
    caja_fecha.insert(0, fecha_actual)
    caja_fecha.config(state="readonly")

    frame_botones = tk.Frame(ventana_registro, bg=color_fondo)
    frame_botones.pack(pady=20)

    tk.Button(frame_botones, text="Guardar Registro", font=fuente_label, bg="#380768", fg="white", width=15, command=guardar_registro).grid(row=0, column=0, padx=10)
    tk.Button(frame_botones, text="Calcular / Reporte", font=fuente_label, bg="#380768", fg="white", width=15, command=generar_reporte).grid(row=0, column=1, padx=10)
    tk.Button(frame_botones, text="Salir", font=fuente_label, bg="#380768", fg="white", width=15, command=salir_app).grid(row=0, column=2, padx=10)

    ventana_registro.protocol("WM_DELETE_WINDOW", salir_app)
    actualizar_costo()

    if ventana_padre is None:
        ventana_registro.mainloop()


if __name__ == "__main__":
    abrir_fase2()