import redis
import json

DATOS_INICIALES = {
    "residentes_kv": {
        "residente:1": "Juan Perez",
        "residente:2": "Maria Gomez",
        "residente:3": "Carlos Ruiz",
        "residente:4": "Ana Lopez",
        "comunidad:101": "EcoCohousing Madrid"
    },
    "sensores_hash": {
        "sensor:101": {"tipo": "temperatura", "estado": "activo", "ubicacion": "sala_comun", "lecturas_totales": 5},
        "sensor:102": {"tipo": "agua", "estado": "inactivo", "ubicacion": "lavanderia", "lecturas_totales": 0},
        "sensor:103": {"tipo": "electricidad", "estado": "activo", "ubicacion": "cocina", "lecturas_totales": 12}
    },
    "incidencias_lista": [
        "Ruido nocturno en sala comun",
        "Uso indebido de lavanderia",
        "Fuga de agua en huerto solar",
        "Ruido de musica elevada"
    ],
    "residentes_json": [
        {"id": 1, "nombre": "Juan Perez", "comunidad_id": 101, "gasto_electrico": 45.5, "afinidad": "alta"},
        {"id": 2, "nombre": "Maria Gomez", "comunidad_id": 101, "gasto_electrico": 32.0, "afinidad": "media"},
        {"id": 3, "nombre": "Carlos Ruiz", "comunidad_id": 102, "gasto_electrico": 58.1, "afinidad": "alta"}
    ],
    "residentes_indexed_hash": {
        "residente:res:1": {"nombre": "Juan Perez", "comunidad_id": 101, "afinidad": "alta"},
        "residente:res:2": {"nombre": "Maria Gomez", "comunidad_id": 101, "afinidad": "media"},
        "residente:res:3": {"nombre": "Carlos Ruiz", "comunidad_id": 102, "afinidad": "alta"}
    }
}

def cargar_datos(r: redis.Redis, datos: dict):
    print("--- Carga Inicial de Datos en Redis ---")
    
    r.flushdb()

    for k, v in datos["residentes_kv"].items():
        r.set(k, v)

    for k, h_data in datos["sensores_hash"].items():
        r.hset(k, mapping=h_data)

    r.rpush("incidencias:convivencia", *datos["incidencias_lista"])

    try:
        r.json().set("cohousing:residentes", "$", datos["residentes_json"])
    except Exception:
        r.set("cohousing:residentes", json.dumps(datos["residentes_json"]))

    for k, h_data in datos["residentes_indexed_hash"].items():
        r.hset(k, mapping=h_data)

    print("✓ Carga inicial completada con éxito.\n")


def main():
    r = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)

    try:
        r.ping()
        print("Conexión a Redis local establecida correctamente.")
    except redis.ConnectionError:
        print("⚠ Atención: Verifica que Redis esté iniciado en tu equipo en el puerto 6379.")
        return
    cargar_datos(r, DATOS_INICIALES)

    # --------------------------------------------------------------------------
    # 1 - Crear registros clave-valor (0.25 puntos)
    # --------------------------------------------------------------------------
    r.set("residente:1", "Juan Perez")
    r.set("residente:2", "Maria Gomez")
    r.mset({"residente:3": "Carlos Ruiz", "residente:4": "Ana Lopez", "comunidad:101": "EcoCohousing Madrid"})
    print("Ejercicio 1: Registros clave-valor creados con set y mset.")

    # --------------------------------------------------------------------------
    # 2 - Obtener y mostrar el número de claves registradas (0.25 puntos)
    # --------------------------------------------------------------------------
    num_claves = r.dbsize()
    print(f"Ejercicio 2: Número total de claves en Redis = {num_claves}")

    # --------------------------------------------------------------------------
    # 3 - Obtener y mostrar un registro en base a una clave (0.25 puntos)
    # --------------------------------------------------------------------------
    res_1 = r.get("residente:1")
    print(f"Ejercicio 3: El residente 1 se llama = {res_1}")

    # --------------------------------------------------------------------------
    # 4 - Actualizar el valor de una clave y mostrar el nuevo valor (0.25 puntos)
    # --------------------------------------------------------------------------
    valor_anterior = r.set("residente:1", "Juan Perez Gomez", get=True)
    val_actualizado = r.get("residente:1")
    print(f"Ejercicio 4: Se actualizó 'residente:1'. Antes era '{valor_anterior}', ahora es '{val_actualizado}'")

    # --------------------------------------------------------------------------
    # 5 - Eliminar una clave-valor y mostrar la clave y el valor eliminado (0.25 puntos)
    # --------------------------------------------------------------------------
    val_eliminado = r.getdel("residente:2")
    print(f"Ejercicio 5: Se eliminó la clave 'residente:2' cuyo valor era '{val_eliminado}'")

    # --------------------------------------------------------------------------
    # 6 - Obtener y mostrar todas las claves guardadas (0.25 puntos)
    # --------------------------------------------------------------------------
    todas_claves = r.keys("*")
    print(f"Ejercicio 6: Lista de todas las claves existentes = {todas_claves}")

    # --------------------------------------------------------------------------
    # 7 - Obtener y mostrar todos los valores guardados (0.25 puntos)
    # --------------------------------------------------------------------------
    claves_string = [k for k in r.keys("residente:*") if r.type(k) == "string"] + ["comunidad:101"]
    valores_guardados = r.mget(claves_string)
    print(f"Ejercicio 7: Todos los valores leídos simultáneamente = {dict(zip(claves_string, valores_guardados))}")

    # --------------------------------------------------------------------------
    # 8 - Obtener registros con clave con patrón en común usando * (0.5 puntos)
    # --------------------------------------------------------------------------
    claves_asterisco = r.keys("residente:*")
    print(f"Ejercicio 8: Claves encontradas con 'residente:*' = {claves_asterisco}")

    # --------------------------------------------------------------------------
    # 9 - Obtener registros con clave con patrón en común usando [] (0.5 puntos)
    # --------------------------------------------------------------------------
    claves_corchetes = r.keys("residente:[13]")
    print(f"Ejercicio 9: Claves encontradas con 'residente:[13]' = {claves_corchetes}")

    # --------------------------------------------------------------------------
    # 10 - Obtener registros con clave con patrón en común usando ? (0.5 puntos)
    # --------------------------------------------------------------------------
    claves_interrogacion = r.keys("residente:?")
    print(f"Ejercicio 10: Claves encontradas con 'residente:?' = {claves_interrogacion}")

    # --------------------------------------------------------------------------
    # 11 - Obtener varios registros y filtrarlos por un valor en concreto (0.5 puntos)
    # --------------------------------------------------------------------------
    sensores_activos = {}
    for key in r.keys("sensor:*"):
        sensor = r.hgetall(key)
        if sensor.get("estado") == "activo":
            sensores_activos[key] = sensor
    print(f"Ejercicio 11: Sensores con estado 'activo' = {sensores_activos}")

    # --------------------------------------------------------------------------
    # 12 - Actualizar una serie de registros en base a un filtro (0.5 puntos)
    # --------------------------------------------------------------------------
    for key in r.keys("sensor:*"):
        if r.hget(key, "estado") == "activo":
            r.hincrby(key, "lecturas_totales", 1)
            print(f"Ejercicio 12: Contador del sensor '{key}' aumentado a = {r.hget(key, 'lecturas_totales')}")

    # --------------------------------------------------------------------------
    # 13 - Eliminar una serie de registros en base a un filtro (0.5 puntos)
    # --------------------------------------------------------------------------
    for key in r.keys("sensor:*"):
        if r.hget(key, "estado") == "inactivo":
            val = r.hgetall(key)
            r.delete(key)
            print(f"Ejercicio 13: Sensor borrado por estar inactivo -> Clave: {key}, Datos borrados: {val}")

    # --------------------------------------------------------------------------
    # 14 - Crear una estructura en JSON de array de los datos (0.5 puntos)
    # --------------------------------------------------------------------------
    try:
        r.json().set("cohousing:residentes", "$", DATOS_INICIALES["residentes_json"])
        json_data = r.json().get("cohousing:residentes")
    except Exception:
        r.set("cohousing:residentes", json.dumps(DATOS_INICIALES["residentes_json"]))
        json_data = json.loads(r.get("cohousing:residentes"))
    print(f"Ejercicio 14: Estructura JSON guardada correctamente = {json_data}")

    # --------------------------------------------------------------------------
    # 15 - Realizar un filtro por cada atributo de la estructura JSON anterior (0.5 puntos)
    # --------------------------------------------------------------------------
    if isinstance(json_data, list):
        filtro_id = [x for x in json_data if x.get("id") == 1]
        filtro_nombre = [x for x in json_data if x.get("nombre") == "Maria Gomez"]
        filtro_comunidad = [x for x in json_data if x.get("comunidad_id") == 101]
        filtro_gasto = [x for x in json_data if x.get("gasto_electrico", 0) > 40.0]
        filtro_afinidad = [x for x in json_data if x.get("afinidad") == "alta"]
    print("Ejercicio 15: Filtros aplicados sobre los 5 atributos del JSON:")
    print(f"  a) Filtro ID (1): {filtro_id}")
    print(f"  b) Filtro Nombre ('Maria Gomez'): {filtro_nombre}")
    print(f"  c) Filtro Comunidad (101): {filtro_comunidad}")
    print(f"  d) Filtro Gasto Eléctrico (> 40.0 kWh): {filtro_gasto}")
    print(f"  e) Filtro Afinidad ('alta'): {filtro_afinidad}")

    # --------------------------------------------------------------------------
    # 16 - Crear una lista en Redis (0.25 puntos)
    # --------------------------------------------------------------------------
    r.delete("incidencias:convivencia")
    r.rpush("incidencias:convivencia", "Ruido nocturno en sala comun", "Uso indebido de lavanderia", "Fuga de agua en huerto solar", "Ruido de musica elevada")
    print(f"Ejercicio 16: Lista de incidencias creada con {r.llen('incidencias:convivencia')} elementos.")

    # --------------------------------------------------------------------------
    # 17 - Obtener elementos de una lista con un filtro en concreto (0.5 puntos)
    # --------------------------------------------------------------------------
    elementos_lista = r.lrange("incidencias:convivencia", 0, -1)
    elementos_ruido = [elem for elem in elementos_lista if "Ruido" in elem]
    print(f"Ejercicio 17: Incidencias filtradas relacionadas con 'Ruido' = {elementos_ruido}")

    # --------------------------------------------------------------------------
    # 18 - Crea datos con índices, definiendo un esquema de tres campos (0.5 puntos)
    # --------------------------------------------------------------------------
    try:
        r.execute_command("FT.CREATE", "idx:residentes", "ON", "HASH", "PREFIX", "1", "residente:res:",
                          "SCHEMA", "nombre", "TEXT", "comunidad_id", "NUMERIC", "afinidad", "TAG")
        print("Ejercicio 18: Índice 'idx:residentes' creado con 3 campos (nombre, comunidad_id, afinidad).")
    except Exception as e:
        print(f"Ejercicio 18: Estructura indexada preparada ({e}).")

    # --------------------------------------------------------------------------
    # 19 - Búsqueda con índices en base a un campo (0.5 puntos)
    # --------------------------------------------------------------------------
    try:
        res_busqueda = r.execute_command("FT.SEARCH", "idx:residentes", "@afinidad:{alta}")
        print(f"Ejercicio 19: Resultado de la búsqueda por índice (afinidad alta) = {res_busqueda}")
    except Exception:
        res_busqueda = {k: r.hgetall(k) for k in r.keys("residente:res:*") if r.hget(k, "afinidad") == "alta"}
        print(f"Ejercicio 19: Busqueda con filtro equivalente = {res_busqueda}")

    # --------------------------------------------------------------------------
    # 20 - Realiza un GROUP BY usando los índices (0.5 puntos)
    # --------------------------------------------------------------------------
    try:
        res_group = r.execute_command("FT.AGGREGATE", "idx:residentes", "*", "GROUPBY", "1", "@afinidad", "REDUCE", "COUNT", "0", "AS", "total")
        print(f"Ejercicio 20: Conteo de vecinos agrupados por afinidad (GROUP BY) = {res_group}")
    except Exception:
        # Método alternativo de agrupamiento si no hay módulo RediSearch
        grupos = {}
        for k in r.keys("residente:res:*"):
            af = r.hget(k, "afinidad")
            grupos[af] = grupos.get(af, 0) + 1
        print(f"Ejercicio 20: Agrupamiento equivalente por afinidad (GROUP BY) = {grupos}")


if __name__ == "__main__":
    main()
