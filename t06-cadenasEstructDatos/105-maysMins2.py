def mayusculas_alternas(texto: str) -> str:
    resultado = ""
    
    for i in range(len(texto)):
        if i % 2 == 0:
            resultado += texto[i].upper()
        else:
            resultado += texto[i].lower()
    
    return resultado

print(mayusculas_alternas("aLEJANdro"))
