import json
import os

ARCHIVO = "datos.json"


def cargar_datos():

    try:
        with open(ARCHIVO, "r", encoding="utf-8") as archivo:
            return json.load(archivo)

    except FileNotFoundError:
        return {
            "clientes": [],
            "motos": [],
            "ordenes": []
        }

    except (json.JSONDecodeError, OSError, UnicodeError) as error:
        print(f"Error al cargar los datos: {error}")
        raise SystemExit(1)


def guardar_datos(datos):

    temporal = ARCHIVO + ".tmp"

    with open(temporal, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, indent=4, ensure_ascii=False)

    os.replace(temporal, ARCHIVO)