from almacenamiento import cargar_datos  # Importa la lectura del JSON.
from clientes import registrar_cliente  # Importa el registro de clientes.
from motos import registrar_moto  # Importa el registro de motocicletas.
from ordenes import crear_orden, consultar_estado

def mostrar_menu():  
    print("\n========== MotoRápido ==========")  
    print("1. Registrar cliente")  
    print("2. Registrar motocicleta") 
    print("3. Crear orden de servicio")  
    print("4. Consultar estado por placa") 
    print("5. Salir")  


def main():  

    datos = cargar_datos()

    while True:  

        mostrar_menu() 

        opcion = input("Seleccione una opción: ").strip()  

        if opcion == "1": 
            registrar_cliente(datos)  

        elif opcion == "2":  
            registrar_moto(datos)  

        elif opcion == "3":  
            crear_orden(datos)  

        elif opcion == "4":  
            consultar_estado(datos)  

        elif opcion == "5":  
            print("Hasta pronto.")  
            break  

        else:  
            print("Error: seleccione una opción del 1 al 5.")  


if __name__ == "__main__":  
    main()  