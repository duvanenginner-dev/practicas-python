#Saca los productos sin repetir de la lista productos.
#Cuenta cuántas veces aparece cada producto en productos y guárdalo en un diccionario.
#Con nombres y precios, arma un diccionario producto → precio.
#Imprime la lista nombres numerada, empezando desde 1, con el formato 1. Mouse.
#Ordena ventas de mayor a menor cantidad.
#Muestra solo el producto más vendido (el de mayor cantidad).


productos = ["Mouse", "Teclado", "Monitor", "Cable", "Mouse", "Cable", "Mouse"]
precios = [25000, 60000, 450000, 8000]
nombres = ["Mouse", "Teclado", "Monitor", "Cable"]
ventas = [
    {"producto": "Mouse", "cantidad": 3},
    {"producto": "Monitor", "cantidad": 1},
    {"producto": "Cable", "cantidad": 10},
    {"producto": "Teclado", "cantidad": 4},
]


#Saca los productos sin repetir de la lista productos.
nuevo_producto = set(productos)
print(nuevo_producto)

#Cuenta cuántas veces aparece cada producto en productos y guárdalo en un diccionario.
dic_duplicados = {items_productos: productos.count(items_productos) for items_productos in productos}
print(dic_duplicados)

#Con nombres y precios, arma un diccionario producto → precio.
diccionario = {nombre: precio for nombre, precio in zip(nombres, precios)}
print(diccionario)

#Ordena ventas de mayor a menor cantidad.
for indice, nombre in enumerate(nombres, start=1):
   print(f"{indice}. {nombre}")

#Muestra solo el producto más vendido (el de mayor cantidad).
mayor_producto_vendido = sorted(ventas, key=lambda cant: cant["cantidad"], reverse=True)[0]
print(f"Producto mas vendido: {mayor_producto_vendido}")


venta_total = 0
for i in ventas:
    if i['producto'] in diccionario:   
        total_parcial = i['cantidad'] * diccionario[i['producto']]
        print(f"Producto: {i['producto']} Cantidad: {i['cantidad']} Total: ${total_parcial}")
        venta_total +=total_parcial
    else:
        print("Este producto no existe")
print(f"Total venta: {venta_total}")