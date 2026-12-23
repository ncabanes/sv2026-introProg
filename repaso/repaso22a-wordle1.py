# Wordle: Letras coincidentes entre dos palabras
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

# Alternativa 1: escribiendo letra a letra

casos = int(input())

for i in range(casos):
    palabra1 = input()
    palabra2 = input()
    
    for pos in range(5):
        if palabra1[pos] == palabra2[pos]:
            print("G", end="")
        else:
            print("B", end="")
    print()
    

