# Reto 03: Pasos en la escalera
# 
# Problema a resolver
# 
# Pepa Taslargas tiene una capacidad envidiable: es capaz de subir varios 
# escalones de una sola vez. Hay gente que puede subir de golpe dos escalones, 
# pero para ella eso es de aficionados. Su habilidad la ha llevado a recorrer el 
# mundo participando en las llamadas carreras verticales, como la carrera de 
# torres más famosa y antigua del mundo en la que los participantes deben subir 
# los 1576 escalones del Empire State Building.
# 
# Una persona normal necesitaría 1576 pasos para subir todos esos escalones. 
# Subiéndolos de dos en dos, son suficientes 788 y de tres en tres solo 526.
# 
# Entrada
# 
# El primer número de la entrada indica cuántos casos de prueba deberán ser 
# procesados.
# 
# A continuación aparecen dos líneas por cada caso de prueba, cada una con un 
# número entre 1 y 1.000.000. El primero indica el número de escalones de una 
# escalera y el segundo cuántos escalones se pueden subir de una sola vez.
# 
# Salida
# 
# Por cada caso de prueba se escribirá el número mínimo de pasos necesarios para 
# subir todos los peldaños.
# 
# Entrada de ejemplo
# 
# 5
# 1576
# 1
# 1576
# 2
# 1576
# 3
# 4000
# 1999
# 3
# 4
# 
# Salida de ejemplo
#  
# 1576
# 788
# 526
# 3
# 1
# 
# Recuerda: tu programa no debe mostrar nada más en pantalla (ni "Dime cuantos 
# escalones", ni "El resultado es", ni nada que no sea estrictamente los 
# resultados esperados).

casos = int(input())

for i in range(casos):
    escalones = int(input())
    salto = int(input())
    if escalones % salto == 0:
        print(escalones // salto)
    else:
        print(escalones // salto + 1)
