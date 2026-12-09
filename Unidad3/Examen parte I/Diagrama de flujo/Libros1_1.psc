
		Algoritmo Libros
		libroL1 = 0
		libroL2 = 0
		
		Escribir "Ingresa el nombre del primer lector"
		Leer nom1
		Escribir "Ingresa el nombre del segundo lector"
		Leer nom2
		
		Repetir
			Escribir "-----MENU DE LECTORES-----"
			Escribir "1. ", nom1
			Escribir "2. ", nom2
			Escribir "3. Salir"
			Escribir "Seleccione un lector"
			Leer opc
			
			Si opc = 1 O opc = 2 Entonces
				
				Si opc = 1 Entonces
					prestamo = libroL1
				SiNo
					prestamo = libroL2
				FinSi
				
				Si prestamo <> 0 Entonces
					Si opc = 1 Entonces
						Escribir nom1, " tiene un libro prestado"
					SiNo
						Escribir nom2, " tiene un libro prestado"
					FinSi
					
					Segun prestamo Hacer
						1:
							Escribir "Libro: El Principito"
						2:
							Escribir "Libro: Don Quijote de la Mancha"
						3:
							Escribir "Libro: Cien años de soledad"
					FinSegun
					
					Escribir "Desea devolverlo?"
					Escribir "1. Si"
					Escribir "2. No"
					Leer opc3
					
					Si opc3 = 1 Entonces
						prestamo = 0
						Escribir "Libro devuelto"
					FinSi
					
				SiNo
					Escribir "-----MENU DE LIBROS-----"
					Escribir "1. El Principito"
					Escribir "2. Don Quijote de la Mancha"
					Escribir "3. Cien años de soledad"
					Escribir "Seleccione un libro"
					Leer opc2
					
					Segun opc2 Hacer
						1:
							Si libroL1 = 1 O libroL2 = 1 Entonces
								Escribir "Libro no disponible"
							SiNo
								prestamo = 1
								Escribir "Libro prestado correctamente"
							FinSi
							
						2:
							Si libroL1 = 2 O libroL2 = 2 Entonces
								Escribir "Libro no disponible"
							SiNo
								prestamo = 2
								Escribir "Libro prestado correctamente"
							FinSi
							
						3:
							Si libroL1 = 3 O libroL2 = 3 Entonces
								Escribir "Libro no disponible"
							SiNo
								prestamo = 3
								Escribir "Libro prestado correctamente"
							FinSi
							
						De Otro Modo:
							Escribir "ERROR: Opcion no valida"
					FinSegun
				FinSi
				
				Si opc = 1 Entonces
					libroL1 = prestamo
				SiNo
					libroL2 = prestamo
				FinSi
				
			SiNo
				Si opc <> 3 Entonces
					Escribir "Opcion no valida"
				FinSi
			FinSi
			
		Hasta Que opc = 3


FinAlgoritmo
