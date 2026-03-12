# Ejercicio 1: Escriba un programa que pida un número entero positivo y:
# ● Imprima la tabla de multiplicar de todos los números desde 1 hasta ese número.
# ● Al final, indique cuál fue la tabla más larga generada.

# Se ingresa un número entero positivo
n = int(input("Ingrese un número entero positivo: "))

# Se imprimen las tablas de multiplicar de todos los numeros desde 1 hasta n

for i in range(1,n+1):
    print(f"Tabla de multiplicar del {i}:")
    for j in range(1, 11):
        print(f"{i} x {j} = {i * j}")


    # Se indica cual fue la tabla mas larga generada
    if i == n:
        print(f"La tabla más larga generada fue la de {i}.")
