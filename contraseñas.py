import tkinter as tk
from tkinter import messagebox
import random
import string
import logging
import datetime
from datetime import datetime
# ---------------- Log ----------------

logging.basicConfig(
    filename="errors.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ---------------- Funciones ----------------

def generar_contrasena():
    try:
        longitud = int(entry_longitud.get())
        mayus = int(entry_mayus.get())
        especiales = int(entry_especiales.get())
        digitos = int(entry_digitos.get())

        if mayus + especiales + digitos > longitud:
            messagebox.showerror("Error", "La suma de caracteres supera la longitud")
            logging.error("La suma de caracteres supera la longitud indicada")
            return

        contrasena = []
        contrasena += random.choices(string.ascii_uppercase, k=mayus)
        contrasena += random.choices(string.punctuation, k=especiales)
        contrasena += random.choices(string.digits, k=digitos)

        resto = longitud - (mayus + especiales + digitos)
        contrasena += random.choices(string.ascii_lowercase, k=resto)

        random.shuffle(contrasena)
        contrasena_final = "".join(contrasena)

        entry_resultado.config(state="normal")
        entry_resultado.delete(0, tk.END)
        entry_resultado.insert(0, contrasena_final)
        entry_resultado.config(state="readonly")

    except ValueError as e:
        logging.error(f"Error al generar contraseña: {e}")
        messagebox.showerror("Error", "Introduce solo números")

def guardar_contrasena():
    contrasena = entry_resultado.get()
    archivo = entry_guardar.get()

    if contrasena == "":
        messagebox.showerror(
            "Error",
            "No se ha podido realizar la operación.\nMotivo: Actualmente no hay ninguna contraseña que guardar."
        )
        logging.error("Intento de guardar sin contraseña generada")
        return

    try:
        contador = 1
        try:
            with open(archivo, "r") as f:
                contador = len(f.readlines()) + 1
        except FileNotFoundError:
            pass

        # Obtener fecha y hora actuales
        ahora = datetime.now()
        timestamp = ahora.strftime("%Y-%m-%d %H:%M:%S")

        with open(archivo, "a") as f:
            f.write(f"[{timestamp}] Contraseña generada {contador}: {contrasena}\n")

        messagebox.showinfo("Éxito", "Contraseña guardada correctamente")

    except Exception as e:
        logging.error(f"Error al guardar contraseña: {e}")
        messagebox.showerror("Error", "No se pudo guardar el archivo")

def recuperar_contrasena():
    archivo = entry_recuperar.get()

    try:
        with open(archivo, "r") as f:
            lineas = f.readlines()

        if not lineas:
            messagebox.showerror("Error", "El archivo está vacío")
            return

        ultima_linea = lineas[-1].strip()
        contrasena = ultima_linea.split(":", 1)[1].strip()

        entry_resultado.config(state="normal")
        entry_resultado.delete(0, tk.END)
        entry_resultado.insert(0, contrasena)
        entry_resultado.config(state="readonly")

    except Exception as e:
        logging.error(f"Error al recuperar contraseña: {e}")
        messagebox.showerror("Error", "No se pudo leer el archivo")

def borrar_campos():
    for entry in [entry_longitud, entry_mayus, entry_especiales, entry_digitos,
                  entry_guardar, entry_recuperar]:
        entry.delete(0, tk.END)

    entry_resultado.config(state="normal")
    entry_resultado.delete(0, tk.END)
    entry_resultado.config(state="readonly")

def cerrar_programa():
    ventana.destroy()

# ---------------- Interfaz ----------------

ventana = tk.Tk()
ventana.title("Generador de Contraseñas")
ventana.geometry("500x600")

# ---------------- Frames ----------------

frame_parametros = tk.LabelFrame(ventana, text="Parámetros de la contraseña", padx=10, pady=10)
frame_parametros.pack(fill="x", padx=10, pady=5)

frame_archivos = tk.LabelFrame(ventana, text="Gestión de archivos", padx=10, pady=10)
frame_archivos.pack(fill="x", padx=10, pady=5)

frame_resultado = tk.LabelFrame(ventana, text="Resultado", padx=10, pady=10)
frame_resultado.pack(fill="x", padx=10, pady=10)

# ---------------- Parámetros ----------------

tk.Label(frame_parametros, text="Longitud").pack()
entry_longitud = tk.Entry(frame_parametros)
entry_longitud.pack()

tk.Label(frame_parametros, text="Mayúsculas").pack()
entry_mayus = tk.Entry(frame_parametros)
entry_mayus.pack()

tk.Label(frame_parametros, text="Especiales").pack()
entry_especiales = tk.Entry(frame_parametros)
entry_especiales.pack()

tk.Label(frame_parametros, text="Dígitos").pack()
entry_digitos = tk.Entry(frame_parametros)
entry_digitos.pack()

tk.Button(frame_parametros, text="Generar nueva contraseña", command=generar_contrasena).pack(pady=5)

# ---------------- Archivos ----------------

tk.Label(frame_archivos, text="Archivo para guardar").pack()
entry_guardar = tk.Entry(frame_archivos)
entry_guardar.pack(fill="x")

tk.Label(frame_archivos, text="Archivo para recuperar").pack()
entry_recuperar = tk.Entry(frame_archivos)
entry_recuperar.pack(fill="x")

tk.Button(frame_archivos, text="Guardar contraseña", command=guardar_contrasena).pack(pady=3)
tk.Button(frame_archivos, text="Recuperar contraseña", command=recuperar_contrasena).pack(pady=3)

# ---------------- Resultado ----------------

entry_resultado = tk.Entry(
    frame_resultado,
    justify="center",
    state="readonly"
)

entry_resultado.pack(fill="x", pady=5)

# ---------------- Botones del final ----------------
# Botón para limpiar los campos
tk.Button(frame_resultado, text="Borrar campos", command=borrar_campos).pack(pady=3)

# Botón para cerrar el programa
boton_cerrar = tk.Button(
    frame_resultado,
    text="Cerrar Programa",
    command=cerrar_programa,
    bg="#f56565", 
    fg="white",   
    font=("Arial", 11, "bold")
)
boton_cerrar.pack(pady=5, fill="x")

ventana.mainloop()
