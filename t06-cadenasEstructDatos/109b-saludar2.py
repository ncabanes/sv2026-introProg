# Crea una función "saludar"; que reciba un nombre y un apellido
# como parámetros y escriba "Hola, " seguido del apellido y del
# nombre

# (Tanto el nombre como el apellido deben aparecer con la 
# primera letra en mayúsculas y el resto en minúsculas).

# saludar("mArcos", "gómez")
# Aparecerá: Hola, Sr. Gómez, Marcos

def saludar(nombre, apellido):
    nombre_ok = nombre[0].upper() + nombre[1:].lower()
    apellido_ok = apellido[0].upper() + apellido[1:].lower()
    print("Hola, Sr." + apellido_ok + ", "+ nombre_ok)

saludar("mArcos", "gómez")
