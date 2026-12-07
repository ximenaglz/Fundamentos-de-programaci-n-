libro3 = "Libro no disponible"

print("Ingrese el nombre del lector")
nom1 = str(input())

opc=0

while opc != 3:
    print("El lector ya cuenta con un libro?")
    print("1.Si")
    print("2.No")
    print("3.Salir")
    opc =int(input())

    if opc == 1:
        print(nom1,"tiene un libro prestado")
        print("Desea devolverlo?")
        print("1.Si")
        print("2.No")
        opc3 =int(input())

        if opc3 == 1:
            libro3 = "Libro disponible"
            print("Libro disponible")

    elif opc == 2:
        print("-----MENÚ DE LIBROS-----")
        print("1.El Principito (Antoine de Saint-Exúpery)")
        print("2.Don Quijote de la mancha (Miguel de Cervantes)")
        print("3.Cien años de soledad (Gabriel García Márquez)")
        print("Selecciones un libro")
        opc2 = int(input())

        if opc2 == 1:
            print("Libro disponible")

        elif opc2 == 2:
            print("Libro disponible")

        elif opc2 == 3:
            print(libro3)

        else:
            print("ERROR") 