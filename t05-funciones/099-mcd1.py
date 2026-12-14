# Máximo común divisor

# Pide al usuario dos números enteros 
# y muestra el mayor de sus divisores comunes.

n1 = int(input("Dime un número: "))
n2 = int(input("Dime otro número: "))

if n1 > n2:
	menor = n2
else:
	menor = n1
	
for i in range(1, menor+1):
	if n1 % i == 0 and n2 % i == 0:
		divisor = i
print("El maximo divisor comun es", divisor)
