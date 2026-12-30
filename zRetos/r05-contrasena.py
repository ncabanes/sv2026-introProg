# Reto 05: Contraseña peculiar
# 
# Hyder y Nikhil están atrapados en una ciudad abandonada y quieren escapar lo 
# antes posible. La única salida es a través del metro, pero para ponerlo en 
# marcha, deben introducir la contraseña correcta.
# 
# En su camino, encontraron una misteriosa cadena de exactamente cinco 
# caracteres. Sospechan que contiene la clave para desbloquear el metro, pero 
# deben averiguar cómo extraer la contraseña a partir de ella.
# 
# También recibieron una pista sobre cómo obtener la contraseña a partir de la 
# cadena, la cual dice:
# 
# La contraseña está compuesta por el primer, tercer y quinto carácter de la 
# cadena, en ese orden.
# 
# ¡Ayúdales a encontrar la contraseña y a escapar de este caos!
# 
# Formato de entrada
# 
# La entrada tendrá varias líneas y terminará con una línea en blanco. Cada una 
# de las líneas contendrá una posible contraseña de 5 letras.
# 
# Formato de salida
# 
# Escribe las contraseñas que deberían probar.
# 
# Entrada
# 
# ORDER
# CHAOS
# WTETC
# 
# 
# Salida
# 
# ODR
# CAS
# WEC

palabra = input()

while palabra != "":
    print(palabra[0] + palabra[2] + palabra[4])
    palabra = input()
    
