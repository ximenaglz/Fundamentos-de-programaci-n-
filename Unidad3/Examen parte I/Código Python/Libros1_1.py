
libroL1 = 0
libroL2 = 0

print("Ingresa el nombre del primer lector")
nom1 = input()

print("Ingresa el nombre del segundo lector")
nom2 = input()

opc = 0

while opc != 3:
    print("-----MENU DE LECTORES-----")
    print("1.", nom1)
    print("2.", nom2)
    print("3. Salir")
    print("Seleccione un lector")
    opc = int(input())

    if opc == 1 or opc == 2:

        if opc == 1:
            prestamo = libroL1
        else:
            prestamo = libroL2

        if prestamo != 0:
            if opc == 1:
                print(nom1, "tiene un libro prestado")
            else:
                print(nom2, "tiene un libro prestado")

            if prestamo == 1:
                print("Libro: El Principito")
            elif prestamo == 2:
                print("Libro: Don Quijote de la Mancha")
            elif prestamo == 3:
                print("Libro: Cien años de soledad")

            print("Desea devolverlo?")
            print("1. Si")
            print("2. No")
            opc3 = int(input())

            if opc3 == 1:
                prestamo = 0
                print("Libro devuelto")

        else:
            print("-----MENU DE LIBROS-----")
            print("1. El Principito")
            print("2. Don Quijote de la Mancha")
            print("3. Cien años de soledad")
            print("Seleccione un libro")
            opc2 = int(input())

            if opc2 == 1:
                if libroL1 == 1 or libroL2 == 1:
                    print("Libro no disponible")
                else:
                    prestamo = 1
                    print("Libro prestado correctamente")

            elif opc2 == 2:
                if libroL1 == 2 or libroL2 == 2:
                    print("Libro no disponible")
                else:
                    prestamo = 2
                    print("Libro prestado correctamente")

            elif opc2 == 3:
                if libroL1 == 3 or libroL2 == 3:
                    print("Libro no disponible")
                else:
                    prestamo = 3
                    print("Libro prestado correctamente")

            else:
                print("ERROR: Opcion no valida")

        if opc == 1:
            libroL1 = prestamo
        else:
            libroL2 = prestamo

    elif opc != 3:
        print("Opcion no valida")

print("Programa finalizado")
