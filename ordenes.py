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



def validar_fecha(fecha):  

    partes = fecha.split("/") 

    if len(partes) != 3:  
        return False  

    dia, mes, anio = partes  

    if len(dia) != 2 or len(mes) != 2 or len(anio) != 4: 
        return False  
    
    if not dia.isdecimal() or not mes.isdecimal() or not anio.isdecimal():  
        return False  

    dia = int(dia)  
    mes = int(mes) 
    anio = int(anio) 

    if mes < 1 or mes > 12 or anio < 1: 
        return False 

    dias_mes = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]  

    if anio % 400 == 0 or (anio % 4 == 0 and anio % 100 != 0): 
        dias_mes[1] = 29 

    if dia < 1 or dia > dias_mes[mes - 1]: 
        return False  

    return True

def consultar_estado(datos):  

    print("\n===== CONSULTA DE ESTADO =====")  

    placa = pedir_placa()  

    if placa is None:  
        return

    ultima_orden = None 

    for orden in datos["ordenes"]:  

        if orden["placa"] == placa:  

            if ultima_orden is None or orden["id"] > ultima_orden["id"]:  
                ultima_orden = orden  

    if ultima_orden is None:  
        print("No existen órdenes para esta motocicleta.")  
        return  

    print(f"Número de orden: {ultima_orden['id']}") 
    print(f"Placa: {ultima_orden['placa']}") 
    print(f"Estado: {ultima_orden['estado']}")  