from almacenamiento import guardar_datos  
from motos import validar_placa
from datetime import date

def pedir_placa():  

    placa = input("Ingrese la placa: ").strip().upper() 

    if not validar_placa(placa): 
        print("Error: placa inválida. Ejemplo: ABC12D.") 
        return None  

    return placa

def buscar_moto(datos, placa):  

    for moto in datos["motos"]:  

        if moto["placa"] == placa:  

            return moto  
    return None

def crear_orden(datos): 

    print("\n===== REGISTRO DE ORDEN DE SERVICIO =====")  

    placa = pedir_placa()  

    if placa is None:  
        return 

    moto = buscar_moto(datos, placa)  

    if moto is None: 
        print("Error: la motocicleta no está registrada.")  
        return 

    while True: 

        motivo = input("Motivo de ingreso: ").strip()  

        if motivo:  
            break  

        print("Error: el motivo es obligatorio.") 

    fecha = date.today().strftime("%d/%m/%Y")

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

def consultar_estado(datos): 

    print("\n===== CONSULTA DE ESTADO =====")  

    placa = pedir_placa()  

    if placa is None:  
        return  

    moto = buscar_moto(datos, placa)  

    if moto is None: 
        print("Error: la motocicleta no está registrada.")  
        return  

    ultima_orden = None 

    for orden in datos["ordenes"]:  

        if orden["placa"] == placa:  

            if ultima_orden is None or orden["id"] > ultima_orden["id"]: 
                ultima_orden = orden  

    if ultima_orden is None:  
        print("La motocicleta está registrada, pero no tiene órdenes de servicio.")  
        return  

    print(f"Número de orden: {ultima_orden['id']}")  
    print(f"Placa: {ultima_orden['placa']}")  
    print(f"Estado: {ultima_orden['estado']}")  