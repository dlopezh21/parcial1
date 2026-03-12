# Ejercicio 2: Cree una función llamada calcular_impuesto(valor, impuesto=19) que:
#● Reciba el precio de un producto y un impuesto (por defecto 19%).
#● Retorne el valor final con impuesto.
#● El programa debe pedir al usuario al menos 3 valores de productos y mostrar el total con impuesto


#Se define la función calcular_impuesto
def calcular_impuesto(valor, impuesto=19):
    return valor + (valor * impuesto / 100)

# Se pide al usuario al 3 valores de productos
productos = []
for i in range(3):
    valor = float(input(f"Ingrese el valor del producto {i+1}: "))
    productos.append(valor)

#Calcula el total
total = sum(calcular_impuesto(producto) for producto in productos)


#Se muestra el total con impuesto:
print(f"El total con impuesto es: {total}")