def identificar_error(codigo, valido):
    if valido:
        return "Sin errores"
    if not codigo.isdigit():
        return "Caracteres no numéricos"
    if len(codigo) != 13:
        return "Longitud incorrecta"
    return "Error en dígito verificador o posible transposición"