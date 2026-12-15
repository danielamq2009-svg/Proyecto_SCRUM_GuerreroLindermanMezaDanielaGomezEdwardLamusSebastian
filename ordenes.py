from almacenamiento import guardar_datos  
from motos import validar_placa

def pedir_placa():  

    placa = input("Ingrese la placa: ").strip().upper() 

    if not validar_placa(placa): 
        print("Error: placa inválida. Ejemplo: ABC12D.") 
        return None  

    return placa


def crear_orden(datos): 

    print("\n===== REGISTRO DE ORDEN DE SERVICIO =====")  

    placa = pedir_placa()  

    if placa is None:  
        return 

    moto_encontrada = False  

    for moto in datos["motos"]:  

        if moto["placa"] == placa: 
            moto_encontrada = True  
            break  

    if not moto_encontrada:  
        print("Error: la motocicleta no está registrada.")
        return 

    while True: 

        motivo = input("Motivo de ingreso: ").strip()  

        if motivo:  
            break  

        print("Error: el motivo es obligatorio.") 

    while True: 

        fecha = input("Fecha de ingreso (DD/MM/AAAA): ").strip()  

        if validar_fecha(fecha): 
            break  

        print("Error: fecha inválida.")  

    nuevo_id = 1  

    for orden in datos["ordenes"]: 

        if orden["id"] >= nuevo_id: 
            nuevo_id = orden["id"] + 1  

    nueva_orden = {  
        "id": nuevo_id, 
        "placa": placa,  
        "motivo": motivo, 
        "estado": "Recibida",  
        "fecha_ingreso": fecha  
    } 

    datos["ordenes"].append(nueva_orden)  

    try:  
        guardar_datos(datos)  
    except OSError: 
        datos["ordenes"].pop()  
        print("Error: no se pudo guardar la orden.")  
        return 

    print("Orden registrada correctamente.") 
    print(f"Número de orden: {nuevo_id}")  
    print(f"Placa: {placa}") 
    print("Estado: Recibida") 