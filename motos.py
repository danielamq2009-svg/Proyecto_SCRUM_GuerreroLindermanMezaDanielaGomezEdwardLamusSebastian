from almacenamiento import guardar_datos


def validar_placa(placa):

    placa = placa.strip().upper()

    if len(placa) != 6:
        return False

    letras = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    numeros = "0123456789"

    for letra in placa[0:3]:
        if letra not in letras:
            return False

    for numero in placa[3:5]:
        if numero not in numeros:
            return False

    if placa[5] not in letras:
        return False

    return True


def registrar_moto(datos):

    print("\n===== REGISTRO DE MOTOCICLETAS =====")

    cedula = input("Cédula del cliente: ").strip()

    cliente_encontrado = False

    for cliente in datos["clientes"]:
        if cliente["cedula"] == cedula:
            cliente_encontrado = True
            break

    if not cliente_encontrado:
        print("Error: el cliente no está registrado.")
        return

    placa = input("Placa: ").strip().upper()

    if not validar_placa(placa):
        print("Error: placa inválida. Ejemplo: ABC12D.")
        return

    for moto in datos["motos"]:
        if moto["placa"] == placa:
            print("Error: la moto ya está registrada.")
            return

    marca = input("Marca: ").strip()
    modelo = input("Modelo: ").strip()
    kilometraje = input("Kilometraje: ").strip()

    if not marca:
        print("Error: la marca es obligatoria.")
        return

    if not modelo:
        print("Error: el modelo es obligatorio.")
        return

    if not kilometraje:
        print("Error: el kilometraje es obligatorio.")
        return

    if not kilometraje.isdecimal():
        print("Error: kilometraje inválido.")
        return

    nueva_moto = {
        "placa": placa,
        "marca": marca,
        "modelo": modelo,
        "kilometraje": int(kilometraje),
        "cedula_cliente": cedula
    }

    datos["motos"].append(nueva_moto)

    guardar_datos(datos)

    print("Motocicleta registrada correctamente.")