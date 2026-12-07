print("-----MENÚ DE PRODUCTOS-----")
print("1.Cuadernos")
print("2.Plumas")
print("Seleccione una opción")
opc = int(input())

if opc == 1:
    print("Ingresa la cantidad que desea comprar")
    cant1 = int(input())
    precio = 45
    disp1 = 10
    if cant1 <= disp1:
        sub1 = cant1 * precio
        rest = disp1 - cant1
        print("Venta realizada correctamente")
        print("Subtotal:",sub1,"pesos")
        print("Quedan:",rest) 

    else:
        print("No hay suficientes productos")

elif opc == 2:
    print("Ingresa la cantidad que desea comprar")
    cant2 = int(input())
    disp2 = 3
    precio2 = 12 
    if cant2 <= disp2:
        sub2 = cant2 * precio2
        rest2 = disp2 - cant2
        print("Venta realizada correctamente")
        print("Subtotal:",sub2,"pesos")
        print("Quedan:",rest2) 
    else:
        print("No hay suficientes productos")

elif opc >= 3:
    print("ERROR")

