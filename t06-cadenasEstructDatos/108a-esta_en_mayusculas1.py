# Crea una función "esta_en_mayusculas", que devuelva True 
# si la cadena que recibe como parámetro está totalmente 
# en mayúsculas, o False en caso contrario.

def esta_en_mayusculas(texto: str) -> bool:
    for letra in texto:
        if letra not in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
            return False
    return True

if esta_en_mayusculas("HOLA"):
    print("Mayúsculas")
else:
    print("No solo mayúsculas")

if esta_en_mayusculas("Adios"):
    print("Mayúsculas")
else:
    print("No solo mayúsculas")
