import re

#NOTAS



def insertar_elemento(empleados):
        while True:
            valorNombre = input("Escriba un nombre: ")
            # Comprueba que no hayas escrito numeros en el nombre:
            if not re.match(r'^[a-zA-ZáéíóúÁÉÍÓÚñÑüÜ\s]+$', valorNombre):
                print("El nombre no puede contener numeros")
                continue

            # Valida si la ID es int
            try:
                claveId = int(input("Escriba su id: "))
            except ValueError:
                print("Debe de escribir un número")
                continue

            # Valida si un elemento con la misma ID ya existe:
            if claveId in empleados:
                print("Error: ya existe un empleado con ese ID")
                continue
            
            empleados[claveId] = valorNombre # El empleado se inserta en el diccionario
            return empleados # y sale de nuevo.

def buscar_elemento(empleados):
    while True:
        # Valida si la ID es int
        try:
            claveId = int(input("Escriba el Id del empleado que busca: "))
        except ValueError: # Para que no escribas algo que no sea un int
            print("Debe de escribir un número")
            continue
        try:
            nombre = empleados[claveId]
        except KeyError: # Excepción especifica por si no se encuentra una key en la biblioteca
            print("No existe ningún empleado con ese ID")
            continue
        # Devuelve un String para mostrarlo en pantalla luego.
        string = 'Id: ', claveId, ' Nombre: ', nombre
        return string

def modificar_elemento(empleados):
    while True:
        # valida ID
        try:
            claveId = int(input("Escriba el Id del empleado que desea modificar: "))
        except ValueError:
            print("Debe de escribir un número")
            continue
        # Valida que exista la ID de empleado en el diccionario
        try:
            nombre = empleados[claveId]
        except KeyError: # Excepción especifica por si no se encuentra una key en la biblioteca
            print("No existe ningún empleado con ese ID")
            continue
        
        # Pregunta si deseamos modificarlo, enseñandonos primero el nombre para comprobar que sea el empleado correcto
        try:
            num = int(input(f"El nombre del empleado es {nombre}, ¿desea cambiarlo? Si: 1  No: 2"))  
        except ValueError:
            print("Debe de escribir un número")
            continue
        # Bucle que te atrapa si no pones 1 o 2 (CONFIRMACIÓN para modificar el empleado seleccionado)
        while num not in (1, 2):
            try:
                num = int(input(f"El nombre del empleado es {nombre} con ID {claveId}, ¿desea cambiarlo? Sí: 1  No: 2: "))
            except ValueError: # Para que no escribas algo que no sea un int
                print("Debe de escribir un número")
                continue

        if num == 1:
            print("Vamos a modificar el nombre")

            while True:
                valorNombre = input("Escriba un nombre: ")
                # Comprueba que no hayas escrito numeros en el nombre:
                if not re.match(r'^[a-zA-ZáéíóúÁÉÍÓÚñÑüÜ\s]+$', valorNombre):
                    print("El nombre no puede contener numeros")
                    continue
                break

            empleados[claveId] = valorNombre

            print("Nombre modificado a ", valorNombre," correctamente!!!")

        elif num == 2:
            print("No se modificará el nombre")
            
        return empleados

def eliminar_elemento(empleados):
    while True:
        # valida ID
        try:
            claveId = int(input("Escriba el Id del empleado que desea eliminar: "))
        except ValueError:
            print("Debe de escribir un número")
            continue
        # Valida que exista la ID de empleado en el diccionario
        try:
            nombre = empleados[claveId]
        except KeyError:
            print("No existe ningún empleado con ese ID")
            continue

        # Pregunta si deseamos eliminarlo, enseñandonos primero el nombre para comprobar que sea el empleado correcto
        try:
            num = int(input(f"El nombre del empleado es {nombre}, ¿desea eliminarlo? Si: 1  No: 2"))  
        except ValueError:
            print("Debe de escribir un número")
            continue
        # Bucle que te atrapa si no pones 1 o 2 (CONFIRMACIÓN CON LOS DATOS QUE DESEAS ELIMINAR)
        while num not in (1, 2):
            try:
                num = int(input(f"El nombre del empleado es {nombre} con ID {claveId}, ¿desea eliminarlo? Sí: 1  No: 2: "))
            except ValueError: # Para que no escribas algo que no sea un int
                print("Debe de escribir un número")
                continue

        if num == 1: # Eliminar el nombre
            print("Vamos a eliminar el nombre")

            del empleados[claveId]

            print("Empleado", nombre, "eliminado correctamente!!!")

        elif num == 2: # No eliminar el nombre
            print("No se eliminara el empleado")
        
        return empleados

def mostrar_todos(empleados):

    if not empleados:
        print("No hay empleados registrados") # Si no hay empleados, muestra este mensaje
    else:
        for clave, valor in empleados.items():
            print(f"ID: {clave} | Nombre: {valor}") # Si hay, los muestra todos en pantalla

def buscar_elemento_nom(empleados):
    count = 0   
    valorNombre = input("Escriba un nombre: ")
    # Comprueba que no hayas escrito numeros en el nombre:
    if not re.match(r'^[a-zA-ZáéíóúÁÉÍÓÚñÑüÜ\s]+$', valorNombre):
        print("El nombre no puede contener numeros")
    else:
        if not empleados:
            print("No hay empleados registrados") # Si no hay empleados, muestra este mensaje
        else:
            for clave, valor in empleados.items():
                if(valor == valorNombre):
                    count += 1
                    print(f"ID: {clave} | Nombre: {valor}") # Si hay, los muestra todos en pantalla

            if(count == 0):
                print("No hay empleados con ese nombre") # Si no encuentra empleados con ese nombre, lo dice.





def menu():
    
    empleados = {}
    opt = ""
    # 1. insertar_elemento(empleados)
    # 2. buscar_elemento(empleados) 
    # 3. modificar_elemento(empleados)
    # 4. eliminar_elemento(empleados)
    # 5. mostrar_todos(empleados)
    # 6. buscar_elemento_nom(empleados)
    # 7. Salir
    while True:
        print("\n========== MENÚ PRINCIPAL ==========" +
        "\n1. Insertar empleado" +
        "\n2. Buscar empleado" +
        "\n3. Modificar empleado" +
        "\n4. Eliminar empleado" +
        "\n5. Mostrar todos los empleados" +
        "\n6. Buscar empleados por nombre" +
        "\n7. Salir" +
        "\n\n====================================")
        opt = input("Escoje una opcion: ")
        match opt:
            case "1":
                empleados = insertar_elemento(empleados)
            case "2":
                string = buscar_elemento(empleados)
                print(string)
            case "3":
                empleados = modificar_elemento(empleados)
            case "4":
                empleados = eliminar_elemento(empleados)
            case "5":
                mostrar_todos(empleados)
            case "6":
                buscar_elemento_nom(empleados)
            case "7":
                print("Saliendo del programa...")
                break
            case _:
                print("Eso no es una opcion valida.")
            

menu()
