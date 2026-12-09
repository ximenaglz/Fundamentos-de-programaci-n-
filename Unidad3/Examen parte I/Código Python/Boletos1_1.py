
print("Ingrese el nombre de la pelicula")
nom = str(input())

total = 0
cant1 = 0
cant2 = 0
cant3 = 0

opc = 0

while opc != 4:
    print("-----TIPO DE BOLETOS-----")
    print("1. General - $80")
    print("2. Estudiante - $50")
    print("3. VIP - $150")
    print("4. Finalizar compra")
    print("Seleccione una opcion")
    opc = int(input())

    if opc == 1:
        print("Ingrese la cantidad de boletos Generales")
        cant = int(input())
        sub1 = cant * 80
        cant1 = cant1 + cant
        total = total + sub1
        print("Subtotal General:", sub1, "pesos")

    elif opc == 2:
        print("Ingrese la cantidad de boletos de Estudiante")
        cant = int(input())
        sub2 = cant * 50
        cant2 = cant2 + cant
        total = total + sub2
        print("Subtotal Estudiante:", sub2, "pesos")

    elif opc == 3:
        print("Ingrese la cantidad de boletos VIP")
        cant = int(input())
        sub3 = cant * 150
        cant3 = cant3 + cant
        total = total + sub3
        print("Subtotal VIP:", sub3, "pesos")

    elif opc != 4:
        print("Opcion no valida")

print("-----RESUMEN DE COMPRA-----")
print("Pelicula:", nom)
print("Boletos Generales:", cant1)
print("Boletos Estudiante:", cant2)
print("Boletos VIP:", cant3)
print("Total a pagar:", total, "pesos")
