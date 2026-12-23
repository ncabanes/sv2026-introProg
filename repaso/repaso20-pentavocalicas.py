# Palabras pentavocálicas: ¿tiene las 5 vocales?
# 
# Entrada de ejemplo
# 4
# albaricoque
# seculariza
# peliagudo
# abracadabra
# 
# Salida de ejemplo
# SI
# NO
# SI
# NO

pruebas = int(input())

for prueba in range(pruebas):
    texto = input()
    if "a" in texto and "e" in texto and "i" in texto \
            and "o" in texto and "u" in texto:
        print("SI")
    else:
        print("NO")
