import tkinter as tk
from tkinter import ttk, messagebox
from collections import deque
from datetime import datetime


# CLASE PARA LOS DATOS DEL AFILIADO
class DatosAfiliado:
    # Clase con los atributos definidos en la tabla de abstraccion
    def __init__(self, tipo_id, numero_id, nombre_completo, ingreso_actual,
                 modalidad_empleo, servicio_deseado, tarifa_afiliacion, fecha_afiliacion):
        self.tipo_id = tipo_id
        self.numero_id = numero_id
        self.nombre_completo = nombre_completo
        self.ingreso_actual = ingreso_actual
        self.modalidad_empleo = modalidad_empleo
        self.servicio_deseado = servicio_deseado
        self.tarifa_afiliacion = tarifa_afiliacion
        self.fecha_afiliacion = fecha_afiliacion


# VENTANA PRINCIPAL Y MANEJO DE LAS ESTRUCTURAS
class VentanaPrincipal:
    def __init__(self, root):
        self.root = root
        self.root.title("Caja Compensándote - Control de Afiliados")
        self.root.geometry("1100x650")
        self.root.protocol("WM_DELETE_WINDOW", self.cerrar_aplicacion)

        # Inicializacion de las 3 estructuras de datos lineales en memoria
        self.pila_datos = []        # Pila (LIFO)
        self.cola_datos = deque()   # Cola (FIFO)
        self.lista_datos = []       # Lista dinamica

        # Configuracion visual
        self.COLOR_FONDO = "#F7F5F0"
        self.COLOR_ACCION_1 = "#A8E6CF"
        self.COLOR_ACCION_2 = "#A2D2FF"
        self.COLOR_ACCION_3 = "#FFDFBA"
        self.COLOR_ACCION_4 = "#FFB7B2"

        self.root.configure(bg=self.COLOR_FONDO)
        self.dibujar_interfaz()

    def dibujar_interfaz(self):
        tk.Label(self.root, text="Caja Compensándote — Control de Afiliaciones", font=("Arial", 14, "bold"), bg=self.COLOR_ACCION_1, pady=10).pack(fill="x")

        contenedor = tk.Frame(self.root, bg=self.COLOR_FONDO)
        contenedor.pack(fill="both", expand=True, padx=10, pady=10)

        # ---------------- FORMULARIO (LADO IZQUIERDO) ----------------
        form = tk.LabelFrame(contenedor, text=" Formulario de Registro ", font=("Arial", 10, "bold"), bg="white")
        form.pack(side="left", fill="y", padx=5)

        tk.Label(form, text="Tipo de ID:", bg="white").pack(anchor="w", padx=5, pady=2)
        self.cmb_tipo = ttk.Combobox(form, values=["CC", "CE", "NUIP", "PAS"], state="readonly")
        self.cmb_tipo.current(0)
        self.cmb_tipo.pack(fill="x", padx=5)

        tk.Label(form, text="Número de ID (Solo números):", bg="white").pack(anchor="w", padx=5, pady=2)
        self.txt_id = tk.Entry(form)
        self.txt_id.pack(fill="x", padx=5)

        tk.Label(form, text="Nombre Completo (Solo letras):", bg="white").pack(anchor="w", padx=5, pady=2)
        self.txt_nombre = tk.Entry(form)
        self.txt_nombre.pack(fill="x", padx=5)

        tk.Label(form, text="Ingresos Actuales ($):", bg="white").pack(anchor="w", padx=5, pady=2)
        self.txt_ingresos = tk.Entry(form)
        self.txt_ingresos.pack(fill="x", padx=5)
        self.txt_ingresos.bind("<KeyRelease>", self.calcular_tarifa)

        tk.Label(form, text="Modalidad de Empleo:", bg="white").pack(anchor="w", padx=5, pady=2)
        self.var_empleo = tk.StringVar(master=self.root, value="Empleado")
        frame_radios = tk.Frame(form, bg="white")
        frame_radios.pack(fill="x", padx=5)
        tk.Radiobutton(frame_radios, text="Empleado", variable=self.var_empleo, value="Empleado", bg="white", command=self.calcular_tarifa).pack(side="left")
        tk.Radiobutton(frame_radios, text="Independiente", variable=self.var_empleo, value="Independiente", bg="white", command=self.calcular_tarifa).pack(side="left")

        tk.Label(form, text="Servicio Deseado:", bg="white").pack(anchor="w", padx=5, pady=2)
        self.cmb_servicio = ttk.Combobox(form, values=["Subsidio de desempleo", "Ingreso a parque", "Curso de formación", "Paquete de viaje", "Medicina preventiva"], state="readonly")
        self.cmb_servicio.current(0)
        self.cmb_servicio.pack(fill="x", padx=5)
        self.cmb_servicio.bind("<<ComboboxSelected>>", self.calcular_tarifa)

        tk.Label(form, text="Tarifa Calculada ($):", bg="white", fg="#1D4ED8", font=("Arial", 9, "bold")).pack(anchor="w", padx=5, pady=(10, 0))
        self.txt_tarifa = tk.Entry(form, state="readonly", font=("Arial", 10, "bold"))
        self.txt_tarifa.pack(fill="x", padx=5)

        tk.Label(form, text="Estructura a procesar:", bg="white").pack(anchor="w", padx=5, pady=(10, 0))
        self.cmb_estructura = ttk.Combobox(form, values=["Pila", "Cola", "Lista"], state="readonly")
        self.cmb_estructura.current(0)
        self.cmb_estructura.pack(fill="x", padx=5)
        self.cmb_estructura.bind("<<ComboboxSelected>>", self.actualizar_vista)

        tk.Label(form, text="Fecha (dd/mm/aaaa):", bg="white").pack(anchor="w", padx=5, pady=2)
        frame_fecha = tk.Frame(form, bg="white")
        frame_fecha.pack(fill="x", padx=5)

        hoy = datetime.now()
        self.spn_dia = tk.Spinbox(frame_fecha, from_=1, to=31, width=3)
        self.spn_dia.delete(0, "end")
        self.spn_dia.insert(0, f"{hoy.day:02d}")
        self.spn_dia.pack(side="left")

        self.spn_mes = tk.Spinbox(frame_fecha, from_=1, to=12, width=3)
        self.spn_mes.delete(0, "end")
        self.spn_mes.insert(0, f"{hoy.month:02d}")
        self.spn_mes.pack(side="left")

        self.spn_anio = tk.Spinbox(frame_fecha, from_=2024, to=2030, width=5)
        self.spn_anio.delete(0, "end")
        self.spn_anio.insert(0, str(hoy.year))
        self.spn_anio.pack(side="left")

        tk.Label(form, text="Reporte de la estructura:", bg="white", fg="#B91C1C", font=("Arial", 9, "bold")).pack(anchor="w", padx=5, pady=(10, 0))
        self.txt_reporte = tk.Entry(form, state="readonly", font=("Arial", 9, "bold"))
        self.txt_reporte.pack(fill="x", padx=5)

        # ---------------- TABLA Y BOTONES (LADO DERECHO) ----------------
        panel_der = tk.Frame(contenedor, bg=self.COLOR_FONDO)
        panel_der.pack(side="right", fill="both", expand=True)

        self.lbl_vista = tk.Label(panel_der, text=" Mostrando: Pila ", font=("Arial", 10, "bold"), bg=self.COLOR_ACCION_2, pady=5)
        self.lbl_vista.pack(fill="x")

        columnas = ("tipo", "id", "nombre", "ingreso", "empleo", "servicio", "tarifa", "fecha")
        self.tabla = ttk.Treeview(panel_der, columns=columnas, show="headings", height=15)
        for col in columnas:
            self.tabla.heading(col, text=col.capitalize())
            self.tabla.column(col, width=90, anchor="center")
        self.tabla.column("nombre", width=150, anchor="w")
        self.tabla.column("servicio", width=120, anchor="w")

        scroll = ttk.Scrollbar(panel_der, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=scroll.set)
        self.tabla.pack(side="top", fill="both", expand=True, pady=5)
        scroll.pack(side="right", fill="y")

        botones = tk.Frame(panel_der, bg=self.COLOR_FONDO)
        botones.pack(fill="x", pady=10)

        tk.Button(botones, text="Registrar", bg=self.COLOR_ACCION_1, font=("Arial", 9, "bold"), command=self.registrar).pack(side="left", padx=5)
        tk.Button(botones, text="Limpiar", bg=self.COLOR_ACCION_3, font=("Arial", 9, "bold"), command=self.limpiar).pack(side="left", padx=5)
        tk.Button(botones, text="Reporte", bg=self.COLOR_ACCION_2, font=("Arial", 9, "bold"), command=self.mostrar_reporte).pack(side="left", padx=5)
        tk.Button(botones, text="Eliminar", bg=self.COLOR_ACCION_4, font=("Arial", 9, "bold"), command=self.eliminar).pack(side="left", padx=5)
        tk.Button(botones, text="Salir", bg="#E5E7EB", font=("Arial", 9, "bold"), command=self.cerrar_aplicacion).pack(side="right", padx=5)

    # LÓGICA Y CÁLCULOS
    def calcular_tarifa(self, event=None):
        texto_ingresos = self.txt_ingresos.get().strip()

        if texto_ingresos == "":
            self.poner_texto_solo_lectura(self.txt_tarifa, "")
            return

        try:
            ingreso = float(texto_ingresos)
            empleo = self.var_empleo.get()
            servicio = self.cmb_servicio.get()
            tarifa_base = 0

            if empleo == "Empleado":
                if ingreso >= 1000000 and ingreso <= 2000000:
                    tarifa_base = 45000
                elif ingreso > 2000000 and ingreso <= 3000000:
                    tarifa_base = 60000
                elif ingreso > 3000000 and ingreso <= 4000000:
                    tarifa_base = 75000
                elif ingreso > 4000000 and ingreso <= 5000000:
                    tarifa_base = 90000
                elif ingreso > 5000000:
                    tarifa_base = 150000
            else:
                if ingreso >= 1000000 and ingreso <= 2000000:
                    tarifa_base = 10000
                elif ingreso > 2000000 and ingreso <= 3000000:
                    tarifa_base = 20000
                elif ingreso > 3000000 and ingreso <= 4000000:
                    tarifa_base = 30000
                elif ingreso > 4000000 and ingreso <= 5000000:
                    tarifa_base = 40000
                elif ingreso > 5000000:
                    tarifa_base = 80000

            adicional = 0
            if servicio == "Ingreso a parque":
                adicional = 2500
            elif servicio == "Curso de formación":
                adicional = 7500
            elif servicio == "Paquete de viaje":
                adicional = 10000
            elif servicio == "Medicina preventiva":
                adicional = ingreso * 0.10

            tarifa_total = tarifa_base + adicional
            self.poner_texto_solo_lectura(self.txt_tarifa, str(tarifa_total))
        except ValueError:
            self.poner_texto_solo_lectura(self.txt_tarifa, "Error en números")

    def poner_texto_solo_lectura(self, campo, texto):
        campo.config(state="normal")
        campo.delete(0, tk.END)
        campo.insert(0, texto)
        campo.config(state="readonly")

    def registrar(self):
        identificacion = self.txt_id.get().strip()
        nombre = self.txt_nombre.get().strip()

        if not identificacion.isdigit():
            messagebox.showerror("Error", "La identificación debe ser solo números.")
            return

        if nombre == "" or not all(c.isalpha() or c.isspace() for c in nombre):
            messagebox.showerror("Error", "El nombre completo debe contener solo letras.")
            return

        if self.txt_tarifa.get() == "" or self.txt_tarifa.get() == "Error en números":
            messagebox.showerror("Error", "Faltan datos para generar la tarifa.")
            return

        ingreso = float(self.txt_ingresos.get())
        tarifa = float(self.txt_tarifa.get())
        fecha = f"{self.spn_dia.get()}/{self.spn_mes.get()}/{self.spn_anio.get()}"

        nuevo_afiliado = DatosAfiliado(
            self.cmb_tipo.get(), identificacion, nombre,
            ingreso, self.var_empleo.get(), self.cmb_servicio.get(),
            tarifa, fecha
        )

        estructura_seleccionada = self.cmb_estructura.get()

        if estructura_seleccionada == "Pila":
            self.pila_datos.append(nuevo_afiliado)
        elif estructura_seleccionada == "Cola":
            self.cola_datos.append(nuevo_afiliado)
        elif estructura_seleccionada == "Lista":
            self.lista_datos.append(nuevo_afiliado)

        self.limpiar()
        self.actualizar_vista()
        messagebox.showinfo("Éxito", f"Datos registrados en la {estructura_seleccionada}.")

    def eliminar(self):
        estructura_seleccionada = self.cmb_estructura.get()

        if estructura_seleccionada == "Pila":
            if len(self.pila_datos) == 0:
                messagebox.showwarning("Aviso", "La Pila está vacía.")
            else:
                if messagebox.askyesno("Confirmar", "¿Seguro que desea desapilar el último registro?"):
                    eliminado = self.pila_datos.pop()
                    messagebox.showinfo("Desapilado", f"Se eliminó a: {eliminado.nombre_completo}")

        elif estructura_seleccionada == "Cola":
            if len(self.cola_datos) == 0:
                messagebox.showwarning("Aviso", "La Cola está vacía.")
            else:
                if messagebox.askyesno("Confirmar", "¿Seguro que desea desencolar el primer registro?"):
                    eliminado = self.cola_datos.popleft()
                    messagebox.showinfo("Desencolado", f"Se eliminó a: {eliminado.nombre_completo}")

        elif estructura_seleccionada == "Lista":
            if len(self.lista_datos) == 0:
                messagebox.showwarning("Aviso", "La Lista está vacía.")
                return

            id_a_buscar = self.txt_id.get().strip()
            if id_a_buscar == "":
                messagebox.showwarning("Falta ID", "Para eliminar en la lista, primero escriba el ID en el formulario.")
                return

            encontrado = None
            for afiliado in self.lista_datos:
                if afiliado.numero_id == id_a_buscar:
                    encontrado = afiliado
                    break

            if encontrado is not None:
                if messagebox.askyesno("Eliminar", f"¿Desea eliminar a {encontrado.nombre_completo}?"):
                    self.lista_datos.remove(encontrado)
                    messagebox.showinfo("Eliminado", "Afiliado borrado de la lista.")
            else:
                messagebox.showerror("Error", "No se encontró un afiliado con ese ID.")

        self.actualizar_vista()

    def mostrar_reporte(self):
        estructura = self.cmb_estructura.get()
        mensaje = ""
        resultado_caja = ""

        if estructura == "Pila":
            suma_tarifas = sum(afiliado.tarifa_afiliacion for afiliado in self.pila_datos)
            resultado_caja = f"Suma Tarifas: ${suma_tarifas}"
            mensaje = f"Reporte de la Pila:\nLa suma de las tarifas registradas es: ${suma_tarifas}"

        elif estructura == "Cola":
            cantidad = len(self.cola_datos)
            resultado_caja = f"Total en Cola: {cantidad}"
            mensaje = f"Reporte de la Cola:\nLa cantidad de registros actualmente es de: {cantidad}"

        elif estructura == "Lista":
            if len(self.lista_datos) > 0:
                suma_ingresos = sum(afiliado.ingreso_actual for afiliado in self.lista_datos)
                promedio = suma_ingresos / len(self.lista_datos)
                resultado_caja = f"Promedio Ingresos: ${promedio}"
                mensaje = f"Reporte de la Lista:\nEl promedio de los ingresos actuales es: ${promedio}"
            else:
                resultado_caja = "Promedio Ingresos: $0"
                mensaje = "La lista está vacía, no hay promedio."

        self.poner_texto_solo_lectura(self.txt_reporte, resultado_caja)
        messagebox.showinfo("Reporte", mensaje)

    def actualizar_vista(self, event=None):
        estructura = self.cmb_estructura.get()
        self.lbl_vista.config(text=f" Mostrando: {estructura} ")

        for item in self.tabla.get_children():
            self.tabla.delete(item)

        datos_a_mostrar = []
        if estructura == "Pila":
            datos_a_mostrar = reversed(self.pila_datos)
        elif estructura == "Cola":
            datos_a_mostrar = self.cola_datos
        elif estructura == "Lista":
            datos_a_mostrar = self.lista_datos

        for obj in datos_a_mostrar:
            self.tabla.insert("", "end", values=(
                obj.tipo_id, obj.numero_id, obj.nombre_completo,
                obj.ingreso_actual, obj.modalidad_empleo,
                obj.servicio_deseado, obj.tarifa_afiliacion, obj.fecha_afiliacion
            ))

        self.mostrar_reporte_silencioso()

    def mostrar_reporte_silencioso(self):
        estructura = self.cmb_estructura.get()
        if estructura == "Pila":
            suma = sum(a.tarifa_afiliacion for a in self.pila_datos)
            self.poner_texto_solo_lectura(self.txt_reporte, f"Suma Tarifas: ${suma}")
        elif estructura == "Cola":
            self.poner_texto_solo_lectura(self.txt_reporte, f"Total en Cola: {len(self.cola_datos)}")
        elif estructura == "Lista":
            if len(self.lista_datos) > 0:
                suma = sum(a.ingreso_actual for a in self.lista_datos)
                self.poner_texto_solo_lectura(self.txt_reporte, f"Promedio Ingresos: ${suma / len(self.lista_datos)}")
            else:
                self.poner_texto_solo_lectura(self.txt_reporte, "Promedio Ingresos: $0")

    def limpiar(self):
        self.txt_id.delete(0, tk.END)
        self.txt_nombre.delete(0, tk.END)
        self.txt_ingresos.delete(0, tk.END)
        self.poner_texto_solo_lectura(self.txt_tarifa, "")
        self.cmb_tipo.current(0)
        self.cmb_servicio.current(0)
        self.var_empleo.set("Empleado")

    def cerrar_aplicacion(self):
        if messagebox.askyesno("Salir", "¿Desea salir de Caja Compensándote?"):
            self.root.destroy()


# Punto de entrada directo para la integracion de la Fase 5
def abrir_fase3(ventana_padre=None):
    ventana = tk.Toplevel(ventana_padre) if ventana_padre else tk.Tk()
    VentanaPrincipal(ventana)
    if ventana_padre is None:
        ventana.mainloop()


if __name__ == "__main__":
    abrir_fase3()