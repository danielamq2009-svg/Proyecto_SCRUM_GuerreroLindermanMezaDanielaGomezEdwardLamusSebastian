import json
import os

ARCHIVO = "datos.json"


def cargar_datos():

    if not os.path.exists(ARCHIVO):
        return {
            "clientes": [],
            "motos": [],
            "ordenes": []
        }

    with open(ARCHIVO, "r", encoding="utf-8") as archivo:
        datos = json.load(archivo)

    return datos


def guardar_datos(datos):

    with open(ARCHIVO, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, indent=4, ensure_ascii=False)