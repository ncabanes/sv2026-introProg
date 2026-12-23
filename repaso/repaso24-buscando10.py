# Buscando el 10

# Cuántos 10 hacen falta para que la media sea 9.5 o superior?

# Ejemplos de entrada
# 
# 9,10,10,9
# 8,9
# 0,0,0,0,0,0,0,0,0,0,0,0,0
# 10,10,10,10
# 7,7,10,10,4,6,4,6,0,6,7,4,6,6,9
# 
# Ejemplos de salida
# 0
# 4
# 247
# 0
# 101

notas = input().split(",")
cantidad = len(notas)
suma = 0
for nota in notas:
    suma += int(nota)

while suma / cantidad < 9.5:
    suma += 10
    cantidad += 1

print(cantidad - len(notas))
