# Ejercicio 5: Cree un programa que:
# 1. Permita ingresar productos con nombre y precio (usando ciclo while, hasta que el usuario escriba "fin").
# 2. Guarde los datos en una lista de diccionarios.
# Ejemplo: [{"nombre": "Manzana", "precio": 2500}, {"nombre":"Leche", "precio": 3500}]
# 3. Defina funciones para:
#○ total_productos(lista) → retorna el número de productos.
#○ precio_promedio(lista) → retorna el precio promedio.
#○ producto_mas_caro(lista) → retorna el nombre y precio del más caro.
#○ producto_mas_barato(lista) → retorna el nombre y precio del más barato.
# 4. Imprima un reporte final con toda la información.


# se crea una lista para guardar los productos

productos = []

# se pide ingresar productos hasta que se escriba "fin"

while True:
    nombre_producto = input("Ingrese el nombre del producto (escriba 'fin' para terminar): ")
    if nombre_producto.lower() == "fin":
        break
    elif nombre_producto.strip():
        precio_producto = int(input("Ingrese el precio del producto: "))
    productos.append({"nombre": nombre_producto, "precio": precio_producto})

# se definen las funciones para total_productos, precio_promedio, producto_mas_caro y producto_mas_barato
def total_productos(lista):
    return len(lista)

def precio_promedio(lista): 
    return sum(productos["precio"] for productos in lista) / len(lista)


def producto_mas_caro(lista):
    return max(lista, key=lambda x: x["precio"])


def producto_mas_barato(lista):
    return min(lista, key=lambda x: x["precio"])


#Se imprime el reporte
print(f"El total de productos es: {total_productos(productos)}")
print(f"El precio promedio de los productos es: {precio_promedio(productos)}")
print(f"El producto mas caro es: {producto_mas_caro(productos)}")
print(f"El producto mas barato es: {producto_mas_barato(productos)}")

#ordenar los productos de mayor al menor precio
print("Productos ordenados de mayor a menor precio:")

for producto in productos:
    productos.sort(key=lambda x: x["precio"], reverse=True)
    print(f"Producto: {producto['nombre']}, Precio: {producto['precio']}")