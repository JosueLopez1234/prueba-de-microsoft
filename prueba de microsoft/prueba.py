def es_palindromo_simple(palabra):
    """
    Versión básica: compara la palabra con su reverso
    """
    # Invertir la palabra usando slicing [::-1]
    palabra_invertida = palabra[::-1]
    
    # Comparar
    if palabra == palabra_invertida:
        return True
    else:
        return False

# Ejemplos de uso:
print("=== SOLUCIÓN SIMPLE ===")
print(es_palindromo_simple("oso"))        # True
print(es_palindromo_simple("python"))     # False
print(es_palindromo_simple("reconocer"))  # True