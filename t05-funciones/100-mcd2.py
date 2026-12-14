# Crea una función "m_c_d(a,b)", que reciba como parámetros 
# dos números enteros y devuelva el mayor de sus divisores 
# comunes. Pruébala.

def m_c_d(n1 : int, n2 : int) -> int:
	if n1>n2:
		menor=n2
	else:
		menor=n1
		
	for i in range(1, menor+1):
		if n1%i==0 and n2%i==0:
			divisor=i
	return divisor

print( m_c_d(20, 30) )
