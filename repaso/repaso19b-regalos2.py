# Regalos: se recibe regalo el 25/12 y el 06/01,
# no los demás días

# Ejemplo de entrada
# 
# 5
# 23 12
# 6 1
# 25 12
# 9 1
# 28 12
# 
# Salida que se debería obtener con esa entrada:
# 
# No regalo
# Regalo
# Regalo
# No regalo
# No regalo

# Versión 2, más directa

pruebas = int(input())

for prueba in range(pruebas):
    texto = input()
    if texto == "25 12" or texto == "6 1":
        print("Regalo")
    else:
        print("No regalo")
