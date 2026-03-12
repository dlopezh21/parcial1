# Ejercicio 3: Cree una función llamada analizar_numeros(*args, **kwargs) que:
#● Reciba múltiples números enteros (usando *args).
#● Reciba parámetros opcionales (kwargs) como:
#○ mostrar_pares=True/False
#○ mostrar_impares=True/False
#● Según las opciones enviadas, imprima los números pares o impares encontrados y
#la cantidad total de cada uno.
#Ejemplo:
#analizar_numeros(1, 2, 3, 4, 5, 6, mostrar_pares=True)
# Salida: Números pares: 2, 4, 6 (Total: 3)


#Se crea la funcion analizar_numeros
def analizar_numeros(*args, **kwargs):
    mostrar_pares = kwargs.get('mostrar_pares', True)
    mostrar_impares = kwargs.get('mostrar_impares', True)

    # Se sacan los numeros pares e impares
    pares = [num for num in args if num % 2 == 0]
    impares = [num for num in args if num % 2 != 0]

    # Se muestra los numeros pares e impares segun las opciones enviadas
    if mostrar_pares:
        print(f"Numeros pares: {pares} (Total: {len(pares)})")
    if mostrar_impares:
        print(f"Numeros impares: {impares} (Total: {len(impares)})")


#Ejemplo de uso
numeros = [1, 2, 3, 4, 5, 6]
analizar_numeros(*numeros, mostrar_pares=True, mostrar_impares=False)
