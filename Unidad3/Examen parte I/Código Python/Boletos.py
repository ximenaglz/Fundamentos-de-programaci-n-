print("Ingrese el nombre de la película")
nombre = str(input())
print("Ingresa la cantidad de boletos")
cant = int(input())
print("-----TIPO DE BOLETOS-----")
print("1.General")
print("2.Estudiante")
print("3.VIP")
print("Seleccione una opción")
opc = int(input())

if opc == 1:
    precio1 = 80
    sub1 = cant * precio1
    print("Costo por boleto:", precio1, "pesos")
    print("Subtotal:", sub1, "pesos")

elif opc == 2:
    precio2 = 50
    sub2= cant * precio2
    print("Costo por boleto:", precio2, "pesos")
    print("Subtotal:", sub2, "pesos")

elif opc == 3:
    precio3 = 150
    sub3 = cant * precio3
    print("Costo por boleto:", precio3, "pesos")
    print("Subtotal:", sub3, "pesos")

else:
    print("Opción no válida")