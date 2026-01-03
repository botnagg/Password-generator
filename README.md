# 🔐 Generador de Contraseñas con Interfaz Gráfica

Este proyecto consiste en un generador de contraseñas desarrollado en **Python** utilizando la librería **Tkinter** para la interfaz gráfica.  
Permite crear contraseñas personalizadas según los parámetros indicados por el usuario, así como guardarlas y recuperarlas desde un archivo.

---

## 📌 Funcionalidades

- Generación de contraseñas personalizadas según:
  - Longitud total
  - Número de mayúsculas
  - Número de dígitos
  - Número de caracteres especiales
- Mezcla aleatoria de los caracteres generados para aumentar la seguridad.
- Guardado de contraseñas en un archivo con **fecha y hora**.
- Recuperación de la última contraseña guardada.
- Interfaz gráfica sencilla e intuitiva.
- Registro de errores en un archivo `errors.log`.

---

## 🖥️ Interfaz gráfica

La interfaz está organizada en tres bloques principales:
1. **Parámetros de la contraseña**: introducción de los valores necesarios para la generación.
2. **Gestión de archivos**: opciones para guardar y recuperar contraseñas.
3. **Resultado y acciones**: visualización de la contraseña generada y botones de control.

El campo de resultado es de solo lectura para evitar modificaciones accidentales.

---

## ⚙️ Tecnologías utilizadas

- Python 3
- Tkinter
- random
- string
- logging
- datetime

---

## 🧠 Lógica de generación de contraseñas

El programa valida que la suma de mayúsculas, dígitos y caracteres especiales no supere la longitud total indicada.  
Una vez validado:
- Se generan los caracteres solicitados de cada tipo.
- El resto de caracteres se completa con letras minúsculas.
- Se mezclan todos los caracteres de forma aleatoria.
- Se muestra la contraseña final al usuario.

Esto garantiza que la contraseña cumpla exactamente los parámetros indicados.

---

## 📁 Gestión de archivos

- Las contraseñas se guardan en el archivo indicado por el usuario.
- Cada contraseña se almacena con un número identificador y una marca de tiempo.
- El programa permite recuperar automáticamente la última contraseña guardada.
- En caso de error, se muestra un mensaje al usuario y se registra el fallo en el archivo de log.

---

## 🧪 Registro de errores

El programa utiliza un sistema de **logging** que almacena los errores producidos durante la ejecución en el archivo `errors.log`.  
Esto facilita el seguimiento y depuración del programa.

---

## ▶️ Ejecución

Ejecutar el archivo principal con Python:

```bash
python contraseñas.py
