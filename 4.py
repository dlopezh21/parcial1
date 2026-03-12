#Ejercicio 4: Implemente un programa que use try–except para simular un cajero automático:
#1. Pedir al usuario el saldo inicial (número entero).
#2. Pedir el monto a retirar.
#3. Validar:
#○ Si el monto no es numérico → "Error: Debe ingresar un número válido".
#○ Si el monto es mayor que el saldo → "Error: Fondos insuficientes".
#○ Si el monto es negativo → "Error: No se permiten valores negativos".
#4. Si todo es correcto, mostrar el saldo restante.

# Se pide el saldo inicial
saldo = int(input("Ingrese el saldo inicial: "))


# Se pide el monto a retirar y se validan las condiciones usando try-except
try:
    monto = float(input("Ingrese el valor a retirar:"))
    if monto > saldo:
        print("Fondos insuficientes")
    elif monto < 0:
        print("No se permiten valores negativos")
    else:
        saldo_restante = saldo - monto
        print(f"Saldo restante: {saldo_restante}")
except ValueError:
    print("Error: debe ingresar un monto válido")
