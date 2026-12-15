print ("Menu en desarrollo")

def mostrar_menu():  
    print("\n========== MotoRápido ==========")  
    print("1. Registrar cliente")  
    print("2. Registrar motocicleta") 
    print("3. Crear orden de servicio")  
    print("4. Consultar estado por placa") 
    print("5. Salir")  


def main():  

    while True:  

        mostrar_menu() 

        opcion = input("Seleccione una opción: ").strip()  

        if opcion == "5":  
            print("Hasta pronto.")  
            break 

        elif opcion in ("1", "2", "3", "4"):  
            print("Función pendiente de integración.") 

        else:  
            print("Opción inválida. Elija del 1 al 5.")  

if __name__ == "__main__":  
    main() 