# Tienes un reloj digital de 7 segmentos LED. Un día, al despertar
# de un sueño de ciencia ficción, te preguntas: ¿cuántas veces se
# encenderán los LED individuales después de X segundos, desde la
# posición 00:00:00?
# 
# Ten en cuenta que cada segundo, todos los LED se apagan y luego
# se encienden los de la siguiente posición.
# 
# Entrada de ejemplo
# 0
# 4
# 1000
# 36000
# 
# Salida de ejemplo
# 36
# 172
# 30630
# 1069232

def cantidad_leds_digito(digito: int) -> int:
    match digito:
        case 0 | 6 | 9:
            return 6
        case 1:
            return 2
        case 2 | 3 | 5:
            return 5
        case 4:
            return 4
        case 7:
            return 3
        case 8:
            return 7


def calcular_leds_totales(segundos_totales: int) -> int:
    leds_totales = 0

    for s in range(segundos_totales + 1):
        horas = s // 3600
        minutos = (s % 3600) // 60
        segundos = s % 60
        
        leds_totales += cantidad_leds_digito(horas // 10)
        leds_totales += cantidad_leds_digito(horas % 10)
        
        leds_totales += cantidad_leds_digito(minutos // 10)
        leds_totales += cantidad_leds_digito(minutos % 10)
        
        leds_totales += cantidad_leds_digito(segundos // 10)
        leds_totales += cantidad_leds_digito(segundos % 10)

    return leds_totales


entrada = input()
while entrada != "":
    print(calcular_leds_totales(int(entrada)))
    entrada = input()
