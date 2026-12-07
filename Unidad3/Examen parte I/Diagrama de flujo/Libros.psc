Algoritmo Libros
	libro3 = "Libro no disponible"
	Escribir "Ingresa el nombre del lector"
	Leer nom1
	Repetir
		Escribir "El lector ya cuenta con un libro?"
		Escribir "1.Si"
		Escribir "2.No"
		Escribir "3. Salir"
		Leer opc
		Si opc = 1 Entonces
			Escribir nom1," tiene un libro prestado"
			Escribir "Desea devolverlo?"
			Escribir "1.Sí"
			Escribir "2.No"
			Leer opc3
			Si opc3 = 1 Entonces
				libro3 = "Libro disponible"
				Escribir "Libro devuelto"
			FinSi
		SiNo
			Si opc = 2 Entonces
				Escribir "-----MENÚ DE LIBROS-----"
				Escribir "1.El Principito (Antoine de Saint-Exupery)"
				Escribir "2. Don Quijote de la mancha (Miguel de Cervantes)"
				Escribir "3. Cien años de soledad (Gabriel García Mrquez)"
				Escribir "Seleccione un libro"
				Leer opc2
			FinSi
			Según opc2 Hacer
				1:
					Escribir "Libro disponible"
				2:
					Escribir "Libro disponible"
				3:
					Escribir libro3
				De Otro Modo:
					Escribir "ERROR"
			FinSegún
		FinSi
	Hasta Que opc=3
FinAlgoritmo
