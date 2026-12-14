# Pide al usuario que escriba una palabra 
# y respóndele si es palíndromo (se lee igual 
# de izquierda a derecha que de derecha a 
# izquierda).

palabra = input("Dime una palabra: ")
longitud = len(palabra)

palabraReves = ""
for i in range(longitud-1, -1, -1):
	palabraReves = palabraReves + palabra[i]

if palabra == palabraReves:
	print("Es palíndromo")
else:
	print("No es palíndromo")
