from almacenamiento import guardar_datos  
from motos import validar_placa

def pedir_placa():  

    placa = input("Ingrese la placa: ").strip().upper() 

    if not validar_placa(placa): 
        print("Error: placa inválida. Ejemplo: ABC12D.") 
        return None  

    return placa