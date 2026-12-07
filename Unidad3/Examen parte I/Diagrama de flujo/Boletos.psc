Algoritmo Boletos
	Escribir "Ingrese el nombre de la pelicula"
	Leer nom
	Escribir "Ingrese la cantidad de boletos"
	Leer cant
	Escribir "-----TIPO DE BOLETOS-----"
	Escribir "1.General"
	Escribir "2.Estudiante"
	Escribir "3.VIP"
	Escribir "Seleccione una opción"
	Leer opc
	Si opc = 1 Entonces
		precio1  =  80
		sub1 = cant * precio1
		Escribir "Costo por boleto:", precio1 " pesos"
		Escribir "Subtotal:", sub1 " pesos"
	SiNo
		Si opc = 2 Entonces
			precio2 = 50
			sub2 = cant * precio2
			Escribir "Costo por boleto:", precio2 " pesos"
			Escribir "Subtotal:", sub2 " pesos"
		SiNo
			Si opc = 3 Entonces
				precio3 = 150
				sub3 = cant * precio3
				Escribir "Costo por boleto:", precio3 " pesos"
				Escribir "Subtotal:", sub3 " pesos"
			SiNo
				Escribir "Opción no válida"
			FinSi
		FinSi
	FinSi
FinAlgoritmo
