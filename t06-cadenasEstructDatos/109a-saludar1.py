# Crea una función "saludar"; que reciba un nombre y un apellido
# como parámetros y escriba "Hola, " seguido del apellido y del
# nombre

# saludar("Marcos", "Gómez")
# Aparecerá: Hola, Sr. Gómez, Marcos

def saludar(nombre, apellido):
	print("Hola, Sr." + apellido + ", "+ nombre)

saludar("Marcos", "Gómez")
