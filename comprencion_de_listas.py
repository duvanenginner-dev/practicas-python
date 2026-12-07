#Una lista solo con los nombres de todos.
#Una lista con los nombres de quienes aprobaron (nota de 3.0 o más).
#Una lista con las notas subidas 0.5 puntos, pero sin pasar de 5.0.
#Un diccionario con nombre como llave y nota como valor.
#Un diccionario igual al anterior, pero solo con los aprobados.

estudiantes = [
    {"nombre": "Ana", "nota": 4.5},
    {"nombre": "Luis", "nota": 2.8},
    {"nombre": "Carla", "nota": 3.6},
    {"nombre": "Pedro", "nota": 1.9},
    {"nombre": "Sofia", "nota": 5.0},
]

#Una lista solo con los nombres de todos.

for estudiante in estudiantes:
    print(f"Nombre: {estudiante["nombre"]}")

print("==========================================")    
estudent = [estudiante["nombre"] for estudiante in estudiantes]
print(estudent)

print("==========================================")
#Una lista con los nombres de quienes aprobaron (nota de 3.0 o más).

for estudiante in estudiantes:
    if estudiante["nota"] >= 3.0:
        print(f"Nombre aprobada: {estudiante["nombre"]}")

print("==========================================")
estudiante_aprobado = [estudiante["nota"] for estudiante in estudiantes if estudiante["nota"] >= 3.0]
print(estudiante_aprobado)

#Una lista con las notas subidas 0.5 puntos, pero sin pasar de 5.0
print("==========================================")
for estudiante in estudiantes:
    if estudiante["nota"] < 5.0:
        puntos = estudiante["nota"] + 0.5
        print(puntos)
    else:
        puntos = estudiante["nota"]
        print(puntos)   
print("==========================================")

sumar_punto = [estudiante["nota"] + 0.5 if estudiante["nota"] < 5.0 else estudiante["nota"] for estudiante in estudiantes]
print(sumar_punto)
print("==========================================")

#Un diccionario con nombre como llave y nota como valor.
dic = {}
for i in estudiantes:
    dic[i["nombre"]] = i["nota"]
print(dic)
print("==========================================")

diccionario = {estudiante["nombre"]: estudiante["nota"] for estudiante in estudiantes}
print(diccionario)
print("==========================================")

#Un diccionario igual al anterior, pero solo con los aprobados.
dic2 = {}
for i in estudiantes:
    if i["nota"] >= 3.0:
        dic2[i["nombre"]] = i["nota"]
print(dic2)
print("==========================================")
diccionario2 = {estudiante["nombre"]: estudiante["nota"] for estudiante in estudiantes if estudiante["nota"] >= 3.0}
print(diccionario2)
print("==========================================")