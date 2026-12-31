# Reto 07: Plinio el Joven
# 
# Plinio el Joven fue un abogado, escritor y científico de la antigua Roma. 
# Ilustre orador seguidor de Cicerón, su primera obra, una tragedia en griego, la 
# escribió con solo 14 años. Aunque la mayoría de sus escritos se han perdido, 
# destacó en poesía y es considerado por algunos críticos el inventor del género 
# literario de la carta escrita para ser publicada.
# 
# Una de sus cartas más famosas es la que dirigió a Tácito, historiador romano, 
# describiendo la erupción del monte Vesubio en la que murió su tío, Plinio el 
# Viejo. Debido a ella, las erupciones de ese tipo se conocen hoy como plinias.
# 
# Plinio el Joven fue joven toda su vida porque, según cuenta la leyenda 
# (seguramente falsa, porque acabamos de inventarla), nació un 29 de febrero, por 
# lo que solo cumplía años una vez de cada cuatro.
# 
# Dada una fecha, ¿podrías decirnos el siguiente cumpleaños de Plinio?
# 
# Entrada
# 
# El programa deberá leer, de la entrada estándar, un primer número indicando 
# cuántos casos de prueba deberán procesarse.
# 
# Cada caso de prueba está compuesto por una fecha en formato DD/MM/AAAA, 
# indicando el día, mes y año de la fecha a consultar, que será siempre correcta. 
# El año estará entre 60 y 1581.
# 
# Salida
# 
# Por cada caso de prueba el programa escribirá, en el mismo formato, la fecha 
# del siguiente cumpleaños de Plinio el Joven, es decir el siguiente 29 de 
# febrero. Los años consultados son anteriores a la reforma Gregoriana ideada por 
# Clavius e impulsada por el papa Gregorio XIII, por lo que se consideran 
# bisiestos todos los años divisibles por 4.
# 
# Si la fecha de entrada es el cumpleaños de Plinio, se indicará el siguiente.
# 
# Entrada de ejemplo
# 
# 3
# 04/12/0061
# 29/02/1500
# 01/01/0444
# 
# Salida de ejemplo
# 
# 29/02/0064
# 29/02/1504
# 29/02/0444

# Ejemplo 2 de solución

pruebas = int(input())

for i in range(pruebas):
    fecha_dada = input()
    lista = fecha_dada.split("/")
    
    dia = int(lista[0])
    mes = int(lista[1])
    anyo = int(lista[2])
        
    if anyo % 4 == 0 and mes == 2 and dia != 29 or anyo % 4 == 0 and mes == 1:
            anyo_siguiente_cumpleanyos = anyo
    else:
        for i in range(anyo+1,anyo+5):
            if i % 4 == 0:
                anyo_siguiente_cumpleanyos = i
                
    longitud_anyo = len(str(anyo_siguiente_cumpleanyos))
    
    print("29/02/" + "0" * (4-longitud_anyo) + str(anyo_siguiente_cumpleanyos))
