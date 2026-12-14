# Pide al usuario que escriba una palabra y 
# muestra cómo sería esa palabra al revés 
# (de la última letra a la primera).

palabra = input("Dime una palabra: ")
longitud = len(palabra)

for i in range(longitud-1, -1, -1):
	print(palabra[i], end="")

# Formas alternativas

for i in range(longitud):
	print(palabra[longitud-i-1], end="")

for i in range(1, longitud+1):
	print(palabra[-i], end="")
