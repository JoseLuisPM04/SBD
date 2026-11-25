from conexion import crearConexion
from redis.commands.json.path import Path
import json

dbRedis = crearConexion()

#1- Crear registros clave-valor(0.25 puntos)
def registrosCV(datos):
    for dato in datos:
        for clave, valor in dato.items():
            dbRedis.set(dato["clave"], dato["valor"])

registros_redis = [ 
    {"clave": "sensor:101:temperatura", "valor": "22.0"},
    {"clave": "sensor:204:electricidad_kw", "valor": "4.45"},
    {"clave": "sensor:05:flujo_agua", "valor": "13.8"},
    {"clave": "sensor:12:humedad_suelo", "valor": "65.2"},
    {"clave": "espacio:lavanderia:estado", "valor": "ocupado"},
    {"clave": "reserva:taller:usuario_actual", "valor": "residente_102"},
    {"clave": "climatizacion:sala_estar:temp_confort", "valor": "21.0"},
    {"clave": "alerta:fuga_agua:vivienda_12", "valor": "detectado_pico_anomalo"},
    {"clave": "acceso:puerta_principal:pin_invitado", "valor": "9843"},
    {"clave": "sensor:102:temperatura", "valor": "23.5"},
    {"clave": "sensor:103:temperatura", "valor": "21.8"},
    {"clave": "sensor:03:temperatura", "valor": "24.8"},
    {"clave": "espacio:gimnasio:estado", "valor": "libre"}
    ]
registrosCV(registros_redis)

print("2 - Obtener y mostrar el número de claves registradas (0.25 puntos)")
claves = dbRedis.keys()
print(f"El numero de claves es: {len(claves)}")

print("3 - Obtener y mostrar un registro en base a una clave (0.25 puntos)")
print(f"Clave : {claves[1]} valor : {dbRedis.get(claves[1])}")


print("4 - Actualizar el valor de una clave y mostrar el nuevo valor(0.25 puntos)")
dbRedis.set(claves[1], 23.0)
print(claves[1], dbRedis.get(claves[1]))

print("5 - Eliminar una clave-valor y mostrar la clave y el valor eliminado(0.25 puntos)")
dbRedis.delete(claves[1])
registrosCV(registros_redis)
print(f"Clave eliminada {claves[1]} y valor eliminado {dbRedis.get(claves[1])}")

print("6 - Obtener y mostrar todas las claves guardadas (0.25 puntos)")
print(claves)

print("7 - Obtener y mostrar todos los valores guardados(0.25 puntos)")
valores = []
for clave in claves:
    if dbRedis.type(clave) == "string":
        valores.append(dbRedis.get(clave))
print(valores)

print("8 - Obtener y mostrar varios registros con una clave con un patrón en común usando * (0.5 puntos)")
patron = "sensor:*"
claves_patron = dbRedis.keys(patron)
print(f"Claves encontradas {claves_patron} para el patron {patron}")

print("9 - Obtener y mostrar varios registros con una clave con un patrón en común usando [] (0.5 puntos)")
patron = "sensor:10[01234]*"
claves_patron = dbRedis.keys(patron)
print(f"Claves encontradas {claves_patron} para el patron {patron}")

print("10 - Obtener y mostrar varios registros con una clave con un patrón en común usando ? (0.5 puntos)")
patron = "sensor:10?*"
claves_patron = dbRedis.keys(patron)
print(f"Claves encontradas {claves_patron} para el patron {patron}")

print("11 - Obtener y mostrar varios registros y filtrarlos por un valor en concreto. (0.5 puntos)")
valor = "22.0"
claves_filtr = {clave: dbRedis.get(clave) for clave in dbRedis.keys("*") if dbRedis.type(clave) == "string" if dbRedis.get(clave) == valor}
print(f"Claves encontradas {claves_filtr} para el valor {valor}")

print("12 - Actualizar una serie de registros en base a un filtro (por ejemplo aumentar su valor en 1 )(0.5 puntos)")
patron = "sensor:*:temperatura"
claves_patron = dbRedis.keys(patron)
for clave in claves_patron:
    dbRedis.set(clave, (float(dbRedis.get(clave))+1.00))
print(f"Aumentado en 1 todos los valores de las claves que coincidan con el valor {patron}")
#Esto es para que no se siga aumentando todo el rato que se prueba algo
registrosCV(registros_redis)

print("13 - Eliminar una serie de registros en base a un filtro (0.5 puntos)")
patron = "sensor:*:temperatura"
claves_patron = dbRedis.keys(patron)
for clave in claves_patron:
    dbRedis.delete(clave)
print(f"Borrando las claves que coincidan con el valor {patron}")
#Esto es para que sigan estando para siguientes pruebas
registrosCV(registros_redis)

print("14 - Crear una estructura en JSON de array de los datos que vayais a almacenar(0.5 puntos)")
dbRedis.json().set("array_json", Path.root_path(), registros_redis)
print(f"Creado el array_json {dbRedis.json().get("array_json")}")

print("15 - Realizar un filtro por cada atributo de la estructura JSON anterior (0.5 puntos)")
sensores = dbRedis.json().get("array_json", Path("$..[?(@.clave =~ '^sensor:10[01234]*')]"))
print("Sensores del 100 al 104")
print(sensores)
espacios = dbRedis.json().get("array_json", Path("$..[?(@.clave =~ '^espacio:lavanderia*')]"))
print("Espacio: lavanderia")
print(espacios)
reservas = dbRedis.json().get("array_json", Path("$..[?(@.clave =~ '^reserva:taller*')]"))
print("Reserva: taller")
print(reservas)

print("16 - Crear una lista en Redis (0.25 puntos)")

print("17 - Obtener elementos de una lista con un filtro en concreto(0.5 puntos)")

print("18 - Crea datos con índices, definiendo un esquema de al menos tres campos (0.5 puntos)")

print("19 - Realiza una búsqueda con índices en base a un campo(0.5 puntos)")

print("20 - Realiza un group  by usando los índices(0.5 puntos)")


dbRedis.close()