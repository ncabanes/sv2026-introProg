# Comida de equipo: ¿Cantidad de mesas para N pèrsonas?
# 
# Entrada de ejemplo
# 8
# 2
# 4
# 6
# 5
# 7
# 3
# 26073
# 59794
# 
# Salida de ejemplo
# Case #1: 1
# Case #2: 1
# Case #3: 2
# Case #4: 2
# Case #5: 3
# Case #6: 1
# Case #7: 13036
# Case #8: 29896

casos = int(input())

for i in range(casos):
    comensales = int(input())
    if comensales == 1 or comensales == 2:
        mesas = 1
    else:
        mesas = (comensales - 1) // 2
    
    print("Case #" + str(i+1)+": "+ str(mesas))
