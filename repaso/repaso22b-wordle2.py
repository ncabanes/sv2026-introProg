# Wordle: Letras coincidentes
# 
# Entrada
# 3
# ABCDE
# EDCBA
# ROUND
# RINGS
# START
# STUNT
# 
# Salida
# BBGBB
# GBBBB
# GGBBG

casos = int(input())

for i in range(casos):
    palabra1 = input()
    palabra2 = input()
    
    respuesta = ""
    for pos in range(5):
        if palabra1[pos] == palabra2[pos]:
            respuesta += "G"
        else:
            respuesta += "B"
    print(respuesta)
    

