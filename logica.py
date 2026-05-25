def calcular_digito_verificador(codigo_12):
    suma = 0
    pasos = []
    for i, caracter in enumerate(codigo_12):
        digito = int(caracter)
        posicion = i + 1
        # Posiciones pares peso 3, impares peso 1
        if posicion % 2 == 0:
            peso = 3
        else:
            peso = 1
        resultado = digito * peso
        suma += resultado
        pasos.append(f"Posición {posicion}: {digito} x {peso} = {resultado}")
    
    residuo = suma % 10
    if residuo == 0:
        digito_final = 0
    else:
        digito_final = 10 - residuo
    return digito_final, suma, residuo, pasos

def validar_codigo_ean13(codigo):
    explicacion = ""
    if not codigo.isdigit():
        return False, "Error: El código contiene caracteres no numéricos."
    if len(codigo) != 13:
        return False, "Error: El código debe tener exactamente 13 dígitos."
    
    codigo_base = codigo[:12]
    digito_real = int(codigo[12])
    
    digito_calculado, suma, residuo, pasos = calcular_digito_verificador(codigo_base)
    
    explicacion += "CÓDIGO INGRESADO\n"
    explicacion += f"{codigo}\n\n"
    explicacion += "PASO 1: MULTIPLICACIONES\n"
    for paso in pasos:
        explicacion += paso + "\n"
    explicacion += "\n"
    explicacion += f"PASO 2: SUMA TOTAL = {suma}\n"
    explicacion += f"PASO 3: {suma} mod 10 = {residuo}\n"
    explicacion += f"PASO 4: Dígito calculado = {digito_calculado}\n"
    explicacion += f"Dígito real = {digito_real}\n\n"
    
    if digito_real == digito_calculado:
        explicacion += "RESULTADO FINAL: EL CÓDIGO ES VÁLIDO"
        return True, explicacion
    else:
        explicacion += "RESULTADO FINAL: EL CÓDIGO ES INVÁLIDO"
        return False, explicacion