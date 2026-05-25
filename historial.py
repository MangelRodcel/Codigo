import json
import os

ARCHIVO = "historial_validaciones.json"

def cargar_historial():
    if not os.path.exists(ARCHIVO):
        return []
    try:
        with open(ARCHIVO, "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    except json.JSONDecodeError:
        return []

def guardar_historial(fecha, codigo, resultado, error):
    historial = cargar_historial()
    nuevo = {
        "fecha": fecha,
        "codigo": codigo,
        "resultado": resultado,
        "error": error
    }
    historial.append(nuevo)
    with open(ARCHIVO, "w", encoding="utf-8") as archivo:
        json.dump(historial, archivo, indent=4, ensure_ascii=False)

def borrar_todo_el_historial():
    with open(ARCHIVO, "w", encoding="utf-8") as archivo:
        json.dump([], archivo, indent=4, ensure_ascii=False)