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

# Versión 1, con "split" (innecesariamente larga)

pruebas = int(input())

for prueba in range(pruebas):
    texto = input()
    trozos = texto.split()
    dia = int(trozos[0])
    mes = int(trozos[1])
    if (dia == 25 and mes == 12) or (dia == 6 and mes == 1):
        print("Regalo")
    else:
        print("No regalo")
