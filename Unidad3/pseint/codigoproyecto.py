Total_conversiones = 0

respuesta = "S"

while respuesta == "S" or respuesta == "s":

    print("Ingresa un número entero")
    numero = float(input())

    while numero < 0 or numero != int(numero):
        print("ERROR:ingresa un número mayor a 0")
        numero = float(input())

    numero = int(numero)

    print("------Menú de conversiones------")
    print("1. Binario")
    print("2. Octal")
    print("3. Hexadecimal")
    print("4. Todas las conversiones anteriores")
    print("Selecciones una opción")
    opcion = int(input())

    if opcion == 1:
       Binario = ""

       if numero == 0:
           Binario = "0"
           print("El resultado es 0")
       else: 
           while numero > 0:
               residuo = numero % 2
               numero = numero // 2
               digito = str(residuo)
               Binario = digito + Binario
           print("El resultado es:", Binario)

    elif opcion == 2:
         Octal = 0
         posicion = 1

         if numero == 0:
             Octal = "0"
             print("El resultado es 0")
         else:
             while numero > 0:
                 residuo = numero % 8 
                 Octal = Octal + residuo * posicion
                 numero = numero // 8
                 posicion = posicion * 10
             print("El resultado es:", Octal)

    elif opcion == 3:
         Hexadecimal = ""

         if numero == 0:
             Hexadecimal = "0"
             print("El resultado es 0")
         else:
             while numero > 0:
                 residuo = numero % 16
                 if residuo < 10:
                    simbolo = str(residuo)
                 else:
                     if residuo == 10:
                        simbolo = "A"
                     elif residuo == 11:
                        simbolo = "B"
                     elif residuo == 12:    
                        simbolo = "C"
                     elif residuo == 13:
                        simbolo = "D"
                     elif residuo == 14:
                        simbolo = "E"
                     elif residuo == 15:
                        simbolo = "F"
                 numero = numero // 16
                 Hexadecimal = simbolo + Hexadecimal
             print("El resultado es:", Hexadecimal)

    elif opcion == 4:
         
         auxiliar = numero
         Binario = ""
         if auxiliar == 0:
            Binario = "0"
        
         else: 
            while auxiliar > 0: 
                residuo = auxiliar % 2
                auxiliar = auxiliar // 2           
                digito = str(residuo)
                Binario = digito + Binario
         

         auxiliar = numero
         Octal = 0
         posicion = 1
         if auxiliar == 0:
            Octal = 0

         else:
            while auxiliar > 0:
                residuo = auxiliar % 8
                Octal = Octal + residuo * posicion
                auxiliar = auxiliar // 8
                posicion = posicion * 10

         auxiliar = numero
         Hexadecimal = ""
         if auxiliar == 0:
            Hexadecimal = "0"

         else:
            while auxiliar > 0:
                residuo = auxiliar % 16
                if residuo < 10:
                   simbolo = str(residuo)

                else:
                   if residuo == 10:
                      simbolo = "A"
                   elif residuo == 11:
                      simbolo = "B"
                   elif residuo == 12:    
                      simbolo = "C"
                   elif residuo == 13:
                      simbolo = "D"
                   elif residuo == 14:
                      simbolo = "E"
                   elif residuo == 15:
                      simbolo = "F"

                auxiliar = auxiliar // 16
                Hexadecimal = simbolo + Hexadecimal

         print("------TODAS LAS CONVERSIONES------")
         print("binario:", Binario)
         print("Octal:", Octal)
         print("Hexadecimal:", Hexadecimal)

    else:
         print("Opción no válida")

    Total_conversiones = Total_conversiones + 1

    print ("Desea realizar otra conversión? (S/N)")
    respuesta = input()

print("Total de conversiones realizadas:", Total_conversiones)
