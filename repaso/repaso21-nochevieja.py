# Nochevieja: ¿Minutos que faltan hasta las uvas?
# 
# Entrada de ejemplo
# 23:45
# 21:30
# 00:01
# 00:00
# 
# Salida de ejemplo
# 15
# 150
# 1439

detalles = input()

while detalles != "00:00":
    hora_minutos = detalles.split(":")
    hora = int(hora_minutos[0])
    minutos = int(hora_minutos[1])
    
    limite = 24 * 60
    print(limite - (hora*60 + minutos))
    
    detalles = input()
