Algoritmo PAPELERIA
	Escribir "-----MENÚ DE PRODUCTOS-----"
	Escribir "1.Cuadernos"
	Escribir "2.Plumas"
	Escribir "Seleccione una opción"
	Leer opc
	Si opc = 1 Entonces
		Escribir "Ingresa la cantidad que desea comprar"
		Leer cant1
		precio = 45
		disp1 = 10
		Si cant1<= disp1 Entonces
			sub1 = cant1 * precio
			rest = disp1 - cant1
			Escribir "Venta realizada correctamente"
			Escribir "Subtotal:", sub1 " pesos"
			Escribir "Quedan:" rest
		SiNo
			Escribir "No hay suficientes productos"
		FinSi
	SiNo
		Si opc = 2 Entonces
			Escribir "Ingresa la cantidad que desea comprar"
			Leer cant2
			disp2 = 3
			precio2 = 12
			Si cant2 <= disp2 Entonces
				sub2 = cant2 * precio2
				rest2 = disp2 - cant2
				Escribir "Venta realizada correctamente"
				Escribir "Subtotal:", sub2 " pesos"
				Escribir "Quedan:" rest2
			SiNo
				Escribir "No hay suficientes productos"
			FinSi
		SiNo
			Escribir "ERROR"
		FinSi
	FinSi
FinAlgoritmo
