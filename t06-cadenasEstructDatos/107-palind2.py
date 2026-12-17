# Pide al usuario que escriba una palabra
# y respóndele si es palíndromo (se lee 
# igual de izquierda a derecha que de 
# derecha a izquierda).

# Versión 2: con [::-1]

palabra = input("Dime una palabra: ")

if palabra == palabra[::-1]:
    print("Es palíndromo")
else:
    print("No es palíndromo")
