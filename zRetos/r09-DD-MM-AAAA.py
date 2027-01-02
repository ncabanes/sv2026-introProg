# Reto 09: DDMM o MMDD
# 
# Recibirás una serie de fechas y tendrás que responder si están en formato 
# DD/MM/AAAA, MM/DD/AAAA o si podría ser cualquier de los dos (AMBOS).
# 
# La primera línea tendrá un número, la cantidad de fechas que debes probar. Cada 
# una de las siguientes líneas tendrá una fecha a analizar.
# 
# Entrada de ejemplo:
# 
# 4
# 21/05/2001
# 10/15/2069
# 05/11/1999
# 29/02/2024
# 
# Salida para esa entrada:
# 
# DD/MM/AAAA
# MM/DD/AAAA
# BOTH
# DD/MM/AAAA

pruebas = int(input())

for i in range(pruebas):
    fecha = input()
    lista = fecha.split("/")
    
    if int(lista[0]) > 12:
        print("DD/MM/AAAA")
    elif int(lista[1]) > 12:
        print("MM/DD/AAAA")
    else:
        print("BOTH")
