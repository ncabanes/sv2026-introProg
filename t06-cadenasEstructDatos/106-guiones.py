# Pide al usuario su nombre y muéstralo con un guión 
# tras cada letra. Por ejemplo, a partir de "Juan" 
# escribirás "J-u-a-n-".

texto = input("Dime una frase ")

for i in range(len(texto)):
    print(texto[i], end="-")

for letra in texto:
    print(letra, end="-")
