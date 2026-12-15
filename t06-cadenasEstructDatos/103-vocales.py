# Pide su nombre al usuario y dile cuántas 
# vocales contiene

nombre = input("Dime tu nombre: ").lower()
vocales = 0

for i in range(len(nombre)):
	if nombre[i] == "a" or nombre[i] == "e" \
			or nombre[i] == "i" or nombre[i] == "o" \
			or nombre[i] == "u":
		vocales += 1

print("Vocales:", vocales)
