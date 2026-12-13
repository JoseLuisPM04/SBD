from conexion import crearConexion
from crud import *

mongo = crearConexion()
bd = "cohousingDB"
tablas = ["lectura_sensores", "reservas_espacios", "incidencias_convivencia"]

colecciones = []
lec_col = crearBD(mongo, bd, tablas[0])
res_col = crearBD(mongo, bd, tablas[1])
inc_col = crearBD(mongo, bd, tablas[2])
colecciones.extend([lec_col, res_col, inc_col])

simular = False

atributos = {
    tablas[0]: [
        "sensor_id",
        "timestamp",
        "tipo_sensor",
        "espacio_id",
        "valor",
        "unidad",
        "alerta",
    ],
    tablas[1]: [
        "espacio_id",
        "fecha_reserva",
        "residente_id",
        "horario",
        "estado_reserva",
        "num_asistentes",
        "equipamiento_solicitado",
    ],
    tablas[2]: [
        "incidencia_id",
        "residente_id",
        "fecha_creacion",
        "titulo",
        "descripcion",
        "categoria",
        "prioridad",
        "estado",
    ],
}

registrosSimulados = {
    tablas[0]: [
        {
            "sensor_id": "SNS-TEMP-001",
            "timestamp": "2026-11-17T08:30:00Z",
            "tipo_sensor": "TEMPERATURA",
            "espacio_id": "ESP-COCINA-01",
            "valor": 23.8,
            "unidad": "ºC",
            "alerta": True,
        },
        {
            "sensor_id": "SNS-HUM-002",
            "timestamp": "2026-11-17T09:00:00Z",
            "tipo_sensor": "HUMEDAD",
            "espacio_id": "ESP-SALA-02",
            "valor": 45.5,
            "unidad": "%",
            "alerta": False,
        },
        {
            "sensor_id": "SNS-CO2-003",
            "timestamp": "2026-11-17T09:15:00Z",
            "tipo_sensor": "CO2",
            "espacio_id": "ESP-TALLER-01",
            "valor": 1200,
            "unidad": "ppm",
            "alerta": True,
        },
        {
            "sensor_id": "SNS-TEMP-004",
            "timestamp": "2026-11-17T10:00:00Z",
            "tipo_sensor": "TEMPERATURA",
            "espacio_id": "ESP-HALL-01",
            "valor": None,
            "unidad": "ºC",
            "alerta": False,
        },
    ],
    tablas[1]: [
        {
            "espacio_id": "ESP-COCINA-01",
            "fecha_reserva": "2026-11-20",
            "residente_id": "RES-8842",
            "horario": {"hora_inicio": "14:00", "hora_fin": "16:00"},
            "estado_reserva": "CONFIRMADA",
            "num_asistentes": 15,
            "equipamiento_solicitado": ["Proyector", "Menaje extra"],
        },
        {
            "espacio_id": "ESP-SALA-02",
            "fecha_reserva": "2026-11-21",
            "residente_id": "RES-1039",
            "horario": {"hora_inicio": "18:00", "hora_fin": "20:00"},
            "estado_reserva": "COMPLETADA",
            "num_asistentes": 8,
            "equipamiento_solicitado": ["Pizarra", "Sillas extra"],
        },
        {
            "espacio_id": "ESP-TALLER-01",
            "fecha_reserva": "2026-11-22",
            "residente_id": "RES-5012",
            "horario": {"hora_inicio": "10:00", "hora_fin": "12:00"},
            "estado_reserva": "CANCELADA",
            "num_asistentes": 4,
            "equipamiento_solicitado": [],
        },
    ],
    tablas[2]: [
        {
            "incidencia_id": "INC-2026-001",
            "residente_id": "RES-1039",
            "fecha_creacion": "2026-11-15T09:15:00Z",
            "titulo": "Lavadora común averiada",
            "descripcion": "La lavadora nº 2 muestra error de drenaje.",
            "categoria": "EQUIPAMIENTO",
            "prioridad": "ALTA",
            "estado": "EN_PROCESO",
        },
        {
            "incidencia_id": "INC-2026-002",
            "residente_id": "RES-8842",
            "fecha_creacion": "2026-11-16T14:30:00Z",
            "titulo": "Fuga de agua en lavabo",
            "descripcion": "Goteo constante en el baño del primer piso.",
            "categoria": "FONTANERIA",
            "prioridad": "MEDIA",
            "estado": "PENDIENTE",
        },
        {
            "incidencia_id": "INC-2026-003",
            "residente_id": "RES-5012",
            "fecha_creacion": "2026-11-17T11:00:00Z",
            "titulo": "Ruido fuera de horario",
            "descripcion": "Música elevada pasadas las 23:00 en la terraza.",
            "categoria": "CONVIVENCIA",
            "prioridad": "BAJA",
            "estado": "RESUELTA",
        },
        {
            "incidencia_id": "INC-2026-004",
            "residente_id": "RES-9001",
            "fecha_creacion": "2026-11-18T08:00:00Z",
            "titulo": "Bombilla fundida en pasillo",
            "descripcion": "Falta iluminación en la planta baja.",
            "categoria": "EQUIPAMIENTO",
            "estado": "PENDIENTE",
        },
    ],
}


def mostrar_resultados(cursor):
    docs = list(cursor)
    print(f"Documentos encontrados ({len(docs)}):")
    for doc in docs:
        print(" ", doc)


def elegir_coleccion(num_opcion, accion_texto):
    while True:
        opcion = input(
            f"{num_opcion} - En cual coleccion quieres {accion_texto}:\n"
            f" 1. {tablas[0]}\n"
            f" 2. {tablas[1]}\n"
            f" 3. {tablas[2]}\n"
            f" 4. Salir\n"
            f" Opcion : "
        ).strip()
        if opcion in ("1", "2", "3"):
            idx = int(opcion) - 1
            return idx, tablas[idx], colecciones[idx]
        if opcion == "4":
            return None, None, None
        print("Opcion invalida, por favor intente de nuevo")


# 1. Insertar un registro
def crearRegistro():
    while True:
        idx, nombre, col = elegir_coleccion(1, "crear el registro")
        if col is None:
            break
        if simular:
            countD(col)
            col.insert_one(registrosSimulados[nombre][0].copy())
            countD(col)
        else:
            countD(col)
            datos = {}
            for campo in atributos.get(nombre, []):
                datos[campo] = input(f"{campo} : ")
            col.insert_one(datos)
            print("Registro insertado:", datos)
            countD(col)

# 2. Insertar varios registros
def crearRegistros():
    while True:
        idx, nombre, col = elegir_coleccion(2, "crear los registros")
        if col is None:
            break
        if simular:
            countD(col)
            res = col.insert_many([d.copy() for d in registrosSimulados[nombre]])
            print(f"Insertados {len(res.inserted_ids)} registros en {nombre}.")
        else:
            cantidad = int(input("Cuantos registros quieres insertar?: "))
            lote = []
            for i in range(cantidad):
                print(f"--- Registro {i + 1} ---")
                datos = {campo: input(f"{campo} : ") for campo in atributos.get(nombre, [])}
                lote.append(datos)
            if lote:
                countD(col)
                res = col.insert_many(lote)
                print(f"Insertados {len(res.inserted_ids)} registros en {nombre}.")


# 3. Actualizar un registro
def actReg():
    while True:
        idx, nombre, col = elegir_coleccion(3, "actualizar un registro")
        if col is None:
            break
        if idx == 0:
            filtro = {"sensor_id": "SNS-TEMP-001"}
            cambio = {"$set": {"alerta": False, "valor": 21.5}}
        elif idx == 1:
            filtro = {"residente_id": "RES-8842", "fecha_reserva": "2026-11-20"}
            cambio = {"$set": {"estado_reserva": "COMPLETADA"}}
        else:
            filtro = {"incidencia_id": "INC-2026-001"}
            cambio = {"$set": {"estado": "RESUELTA"}}
        res = col.update_one(filtro, cambio)
        countD(col)
        print(f"Modificados: {res.modified_count} con filtro {filtro}")


# 4. Actualizar varios registros
def actRegs():
    while True:
        idx, nombre, col = elegir_coleccion(4, "actualizar varios registros")
        if col is None:
            break
        if idx == 0:
            filtro = {"alerta": True}
            cambio = {"$set": {"revisado": True}}
        elif idx == 1:
            filtro = {"estado_reserva": "CONFIRMADA"}
            cambio = {"$set": {"estado_reserva": "COMPLETADA"}}
        else:
            filtro = {"estado": "PENDIENTE"}
            cambio = {"$set": {"prioridad": "ALTA"}}
        res = col.update_many(filtro, cambio)
        print(f"Modificados: {res.modified_count} con filtro {filtro}")


# 5. Obtener varios registros por un filtro de un atributo
def obtFilt():
    while True:
        idx, nombre, col = elegir_coleccion(5, "consultar por un atributo")
        if col is None:
            break
        if idx == 0:
            filtro = {"tipo_sensor": "TEMPERATURA"}
        elif idx == 1:
            filtro = {"estado_reserva": "CONFIRMADA"}
        else:
            filtro = {"estado": "PENDIENTE"}
        mostrar_resultados(col.find(filtro))


# 6. Obtener varios registros por un filtro de varios atributos
def obtFilts():
    while True:
        idx, nombre, col = elegir_coleccion(6, "consultar por varios atributos")
        if col is None:
            break
        if idx == 0:
            filtro = {"tipo_sensor": "CO2", "alerta": True}
        elif idx == 1:
            filtro = {"espacio_id": "ESP-COCINA-01", "estado_reserva": "CONFIRMADA"}
        else:
            filtro = {"categoria": "EQUIPAMIENTO", "estado": "EN_PROCESO"}
        mostrar_resultados(col.find(filtro))


# 7. Obtener registros que NO tengan valores nulos en un atributo
def obtNoNull():
    while True:
        idx, nombre, col = elegir_coleccion(7, "buscar valores no nulos")
        if col is None:
            break
        campo = "valor" if idx == 0 else ("num_asistentes" if idx == 1 else "prioridad")
        filtro = {campo: {"$ne": None}}
        print(f"Campo sin nulos: '{campo}'")
        mostrar_resultados(col.find(filtro))


# 8. Obtener registros que NO tengan un atributo en concreto
def obtNoAttr():
    while True:
        idx, nombre, col = elegir_coleccion(8, "buscar registros sin un atributo")
        if col is None:
            break
        campo = "revisado" if idx == 0 else ("notas" if idx == 1 else "prioridad")
        filtro = {campo: {"$exists": False}}
        print(f"Registros sin el campo '{campo}':")
        mostrar_resultados(col.find(filtro))


# 9. Obtener registros cuyo valor coincida con una lista ($in)
def obtCoincList():
    while True:
        idx, nombre, col = elegir_coleccion(9, "buscar coincidencias en lista")
        if col is None:
            break
        if idx == 0:
            filtro = {"tipo_sensor": {"$in": ["TEMPERATURA", "CO2"]}}
        elif idx == 1:
            filtro = {"estado_reserva": {"$in": ["CONFIRMADA", "COMPLETADA"]}}
        else:
            filtro = {"prioridad": {"$in": ["ALTA", "MEDIA"]}}
        mostrar_resultados(col.find(filtro))


# 10. Obtener registros con atributo numérico superior al filtro ($gt)
def obtNumMay():
    while True:
        idx, nombre, col = elegir_coleccion(10, "filtrar por valor numérico mayor")
        if col is None:
            break
        if idx == 0:
            filtro = {"valor": {"$gt": 50}}
        elif idx == 1:
            filtro = {"num_asistentes": {"$gt": 10}}
        else:
            filtro = {"incidencia_id": {"$gt": "INC-2026-001"}}
        mostrar_resultados(col.find(filtro))


# 11. Obtener registros que cumplan una condición u otra ($or)
def obtCondOR():
    while True:
        idx, nombre, col = elegir_coleccion(11, "consultar con condicion OR")
        if col is None:
            break
        if idx == 0:
            filtro = {"$or": [{"tipo_sensor": "CO2"}, {"alerta": True}]}
        elif idx == 1:
            filtro = {"$or": [{"estado_reserva": "CANCELADA"}, {"num_asistentes": {"$gt": 12}}]}
        else:
            filtro = {"$or": [{"prioridad": "ALTA"}, {"categoria": "FONTANERIA"}]}
        mostrar_resultados(col.find(filtro))


# 12. Obtener registros que NO cumplan una condición ($not / $ne)
def obtNoCond():
    while True:
        idx, nombre, col = elegir_coleccion(12, "excluir una condicion")
        if col is None:
            break
        if idx == 0:
            filtro = {"valor": {"$not": {"$gt": 100}}}
        elif idx == 1:
            filtro = {"estado_reserva": {"$not": {"$eq": "CANCELADA"}}}
        else:
            filtro = {"estado": {"$not": {"$eq": "RESUELTA"}}}
        mostrar_resultados(col.find(filtro))


# 13. Eliminar un registro
def delReg():
    while True:
        idx, nombre, col = elegir_coleccion(13, "eliminar un registro")
        if col is None:
            break
        if idx == 0:
            filtro = {"sensor_id": "SNS-TEMP-004"}
        elif idx == 1:
            filtro = {"estado_reserva": "CANCELADA"}
        else:
            filtro = {"incidencia_id": "INC-2026-004"}
        res = col.delete_one(filtro)
        print(f"Eliminados: {res.deleted_count} con filtro {filtro}")


# 14. Eliminar varios registros
def delRegs():
    while True:
        idx, nombre, col = elegir_coleccion(14, "eliminar varios registros")
        if col is None:
            break
        if idx == 0:
            filtro = {"alerta": False}
        elif idx == 1:
            filtro = {"estado_reserva": "CANCELADA"}
        else:
            filtro = {"estado": "RESUELTA"}
        res = col.delete_many(filtro)
        print(f"Eliminados: {res.deleted_count} con filtro {filtro}")


# 15. Búsqueda ordenada ascendente
def selAsc():
    while True:
        idx, nombre, col = elegir_coleccion(15, "ordenar de forma ascendente")
        if col is None:
            break
        campo = "timestamp" if idx == 0 else ("fecha_reserva" if idx == 1 else "fecha_creacion")
        mostrar_resultados(col.find().sort(campo, 1))


# 16. Búsqueda ordenada descendente
def selDesc():
    while True:
        idx, nombre, col = elegir_coleccion(16, "ordenar de forma descendente")
        if col is None:
            break
        campo = "valor" if idx == 0 else ("num_asistentes" if idx == 1 else "fecha_creacion")
        mostrar_resultados(col.find().sort(campo, -1))


# 17. Búsqueda limitada a 10 registros
def selLim10():
    while True:
        idx, nombre, col = elegir_coleccion(17, "limitar a 10 registros")
        if col is None:
            break
        mostrar_resultados(col.find().limit(10))


# 18. Filtrar por expresión regular ($regex)
def selExpr():
    while True:
        idx, nombre, col = elegir_coleccion(18, "filtrar por expresion regular")
        if col is None:
            break
        if idx == 0:
            filtro = {"espacio_id": {"$regex": r"^ESP-COCINA", "$options": "i"}}
        elif idx == 1:
            filtro = {"residente_id": {"$regex": r"^RES-88"}}
        else:
            filtro = {"titulo": {"$regex": r"agua|lavadora", "$options": "i"}}
        mostrar_resultados(col.find(filtro))


# 19. Filtrar con operación de tipo Array ($all / $size / $elemMatch)
def selArray():
    while True:
        idx, nombre, col = elegir_coleccion(19, "filtrar con operacion de Array")
        if col is None:
            break
        if idx == 0:
            filtro = {"tipo_sensor": {"$in": ["TEMPERATURA", "HUMEDAD"]}}
        elif idx == 1:
            filtro = {"equipamiento_solicitado": {"$all": ["Proyector"]}}
        else:
            filtro = {"incidencia_id": {"$in": ["INC-2026-001", "INC-2026-002"]}}
        mostrar_resultados(col.find(filtro))


# 20. Filtrar con operación de tipo Evaluation que NO sea regex ($expr o $mod)
def selEvaNoRegex():
    while True:
        idx, nombre, col = elegir_coleccion(20, "filtrar con Evaluation (no regex)")
        if col is None:
            break
        if idx == 0:
            filtro = {"$expr": {"$gt": ["$valor", 40]}}
        elif idx == 1:
            filtro = {"$expr": {"$gte": ["$num_asistentes", 8]}}
        else:
            filtro = {"$expr": {"$eq": ["$estado", "PENDIENTE"]}}
        mostrar_resultados(col.find(filtro))


def menu():
    print("1 - Inserta un registro en una Colección")
    print("2 - Insertar varios registros en una Coleccion")
    print("3 - Actualizar un registro de una Colección")
    print("4 - Actualizar varios registros en una Colección")
    print("5 - Obtener varios registros por un filtro de un atributo dentro de una Colección")
    print("6 - Obtener varios registros por un filtro por varios atributos dentro de una Colección")
    print("7 - Obtener todos los registros que no tengan valores nulos en un atributo dentro de una Colección")
    print("8 - Obtener todos los registros que no tengan un atributo en concreto dentro de una Colección")
    print("9 - Obtener todos los registros que tengan un valor que coincida con una lista de valores.")
    print("10 - Obtener todos los registros que tengan un atributo numérico y que su valor sea superior al especificado en el filtro.")
    print("11 - Obtener todos los registros que cumpla una condición u otra")
    print("12 - Obtener todos los registros que no cumplan una condición en concreto")
    print("13 - Eliminar un registro de una Colección")
    print("14 - Eliminar varios registros de una Colección")
    print("15 - Realiza una búsqueda y ordenala de forma ascedente.")
    print("16 - Realiza una búsqueda y ordenala de forma descendente.")
    print("17 - Realiza una búsqueda que este limitada por 10 registros.")
    print("18 - Realizar una operación que filtre por una expresión regular.")
    print("19 - Realizar una operación que filtre con una operación de tipo Array")
    print("20 - Realizar una operación que filtre con una operación de tipo Evaluation, que no sea regex.")
    print("21 - Finalizar")


def main():
    global simular
    resp = input(
        "Quieres que se añadan los que ya estan predeterminados en vez de añadir a mano(SI/NO): "
    ).strip().upper()
    simular = resp in ("SI", "S")
    countD(lec_col)
    countD(res_col)
    countD(inc_col)
    while True:
        menu()
        opcionM = input("Que accion quieres realizar: ").strip()
        match opcionM:
            case "1":
                crearRegistro()
            case "2":
                crearRegistros()
            case "3":
                actReg()
            case "4":
                actRegs()
            case "5":
                obtFilt()
            case "6":
                obtFilts()
            case "7":
                obtNoNull()
            case "8":
                obtNoAttr()
            case "9":
                obtCoincList()
            case "10":
                obtNumMay()
            case "11":
                obtCondOR()
            case "12":
                obtNoCond()
            case "13":
                delReg()
            case "14":
                delRegs()
            case "15":
                selAsc()
            case "16":
                selDesc()
            case "17":
                selLim10()
            case "18":
                selExpr()
            case "19":
                selArray()
            case "20":
                selEvaNoRegex()
            case "21":
                break
            case _:
                print("Opcion invalida, por favor intente de nuevo")

    mongo.close()


if __name__ == "__main__":
    main()