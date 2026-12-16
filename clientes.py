from almacenamiento import guardar_datos


def registrar_cliente(datos):

    print("\n===== REGISTRO DE CLIENTES =====")

    nombre = input("Nombre: ").strip()
    cedula = input("Cédula: ").strip()
    celular = input("Celular: ").strip()

    if not nombre:
        print("Error: el nombre es obligatorio.")
        return

    if not cedula:
        print("Error: la cédula es obligatoria.")
        return

    if not celular:
        print("Error: el celular es obligatorio.")
        return

    if not cedula.isdigit():
        print("Error: la cédula debe contener números.")
        return

    if not celular.isdigit():
        print("Error: el celular debe contener números.")
        return

    for cliente in datos["clientes"]:
        if cliente["cedula"] == cedula:
            print("El cliente ya está registrado.")
            return

    nuevo_cliente = {
        "nombre": nombre,
        "cedula": cedula,
        "celular": celular
    }

    datos["clientes"].append(nuevo_cliente)

    guardar_datos(datos)

    print("Cliente registrado correctamente.")