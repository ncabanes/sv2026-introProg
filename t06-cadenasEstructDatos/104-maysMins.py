# Muestra una cadena alternando letras mayúsculas y 
# minúsculas (por ejemplo, a partir de "Nacho" se 
# obtendría "NaChO"). 

palabra = input("Dime una palabra: ")

for i in range(len(palabra)):
    if i % 2 == 0:
        print(palabra[i].upper(), end="")
    else:
        print(palabra[i].lower(), end="")
    

