# Reto 02: Contando en la arena
# 
# Escribir tantos 1 como se indiquen. Se debe repetir hasta 
# que el número introducido sea 0.
# 
# Entrada de ejemplo
# 1
# 4
# 6
# 0
# 
# Salida de ejemplo
# 1
# 1111
# 111111

unos = int(input())

while unos != 0:
    print("1" * unos)
    unos = int(input())
