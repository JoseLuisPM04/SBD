import json

from sesion import getClientDynamoDB, getClientRDS, getResourceDynamoDB
from tablas import crearTabla
from crud import *
from decimal import Decimal
from boto3.dynamodb.conditions import Attr
import mysql.connector

#VARIABLES
dynamodb = getClientDynamoDB()
resource = getResourceDynamoDB()
rds = getClientRDS()
endpointRDS = None
tablas= ['lecturas_sensores', 'reservas_espacios', 'incidencias_convivencia']
datos_lecturas_sensores = [ 
    { 
        "sensor_id": "SNS-TEMP-001", 
        "timestamp": "2026-11-17T08:30:00Z", 
        "valor": Decimal('21.5'), 
        "unidad": "ºC", 
        "humedad_pct": 45, 
        "nivel_bateria_pct": 92, 
        "alerta": False,
    }, 
    { 
        "sensor_id": "SNS-CO2-002", 
        "timestamp": "2026-11-17T08:31:00Z", 
        "valor": 1050, 
        "unidad": "ppm", 
        "nivel_bateria_pct": 78, 
        "alerta": True, 
        "mensaje_alerta": "Ventilación necesaria en Sala Común" 
    }, 
    { 
        "sensor_id": "SNS-AGUA-003", 
        "timestamp": "2026-11-17T08:31:15Z", 
        "valor": Decimal('14.2'), 
        "unidad": "L/min", 
        "nivel_bateria_pct": 64, 
        "alerta": False,
    } ]
datos_reservas_espacios = [ 
    { 
        "espacio_id": "ESP-COCINA-01", 
        "fecha_reserva": "2026-11-20", 
        "estado_reserva": "CONFIRMADA", # Atributo indexado en LSI 
        "reserva_id": "RESV-2026-101", 
        "residente_id": "RES-8842", 
        "hora_inicio": "13:00", 
        "hora_fin": "16:00", 
        "motivo": "Comida comunitaria de fin de semana", 
        "num_asistentes": 12 
    }, 
    { 
        "espacio_id": "ESP-COCINA-01", 
        "fecha_reserva": "2026-11-22", 
        "estado_reserva": "PENDIENTE", # Atributo indexado en LSI 
        "reserva_id": "RESV-2026-102", 
        "residente_id": "RES-1039", 
        "hora_inicio": "20:00", 
        "hora_fin": "22:30", 
        "motivo": "Taller de cocina de aprovechamiento", 
        "num_asistentes": 6 
    }, 
    { 
        "espacio_id": "ESP-SALA-POLY", 
        "fecha_reserva": "2026-11-21", 
        "estado_reserva": "CANCELADA", # Atributo indexado en LSI 
        "reserva_id": "RESV-2026-103", 
        "residente_id": "RES-5521", 
        "hora_inicio": "18:00", 
        "hora_fin": "20:00", 
        "motivo": "Proyección de cine",
        "num_asistentes": 15 
    } ]
datos_incidencias_convivencia = [ 
    { 
        "incidencia_id": "INC-2026-001", 
        "residente_id": "RES-8842", # GSI Partition Key 
        "fecha_creacion": "2026-11-10T14:20:00Z", # GSI Sort Key 
        "titulo": "Música elevada fuera de horario", 
        "descripcion": "Ruido en la sala polivalente pasadas las 23:00h.", 
        "categoria": "RUIDO", 
        "estado": "RESUELTA", 
        "prioridad": "MEDIA" 
    }, 
    { 
        "incidencia_id": "INC-2026-002", 
        "residente_id": "RES-1039", # GSI Partition Key 
        "fecha_creacion": "2026-11-15T09:15:00Z", # GSI Sort Key 
        "titulo": "Lavadora común averiada", 
        "descripcion": "La lavadora nº 2 muestra error de drenaje.", 
        "categoria": "EQUIPAMIENTO", 
        "estado": "EN_REVISION", 
        "prioridad": "ALTA" 
    }, 
    { 
        "incidencia_id": "INC-2026-003", 
        "residente_id": "RES-8842", # GSI Partition Key 
        "fecha_creacion": "2026-11-16T18:45:00Z", # GSI Sort Key 
        "titulo": "Limpieza pendiente en cocina", 
        "descripcion": "Faltó limpiar la vitrocerámica tras el turno de comida.", 
        "categoria": "LIMPIEZA", 
        "estado": "PENDIENTE", 
        "prioridad": "BAJA" 
    } ]

#EJERCICIOS DYNAMODB
def ejer1():
    print("Ejercicio: Crear al menos 3 tablas: Una sin indice local ni global. Otra con un Índice Local. Otra con un Índice Global")
    crearTabla(dynamodb=dynamodb)

def ejer2():
    print(f"\n\n Ejercicio: Crear tres registros en cada tabla")
    #DATOS EN LECTURA SENSORES
    print(f"\nLos datos actuales de la tabla {tablas[0]}")
    print(getAllD(resource, tablas[0])["Items"])
    putD(resource, tablas[0], datos_lecturas_sensores)
    print(f"\nLa tabla {tablas[0]} despues de insertar los datos")
    print(getAllD(resource, tablas[0])["Items"])

    #DATOS EN RESERVA_ESPACIOS
    print(f"\nLos datos actuales de la tabla {tablas[1]}")
    print(getAllD(resource, tablas[1])["Items"])
    putD(resource, tablas[1], datos_reservas_espacios)
    print(f"\nLa tabla {tablas[1]} despues de insertar los datos")
    print(getAllD(resource, tablas[1])["Items"])

    #DATOS EN INCIDENCIAS_CONVIVENCIA
    print(f"\nLos datos actuales de la tabla {tablas[2]}")
    print(getAllD(resource, tablas[2])["Items"])
    putD(resource, tablas[2], datos_incidencias_convivencia)
    print(f"\nLa tabla {tablas[2]} despues de insertar los datos")
    print(getAllD(resource, tablas[2])["Items"])

    print(f"\nDATOS INSERTADOS EN TODAS LAS TABLAS")

def ejer3():
    print(f"\n\n Ejercicio: Obtener un registro de cada tabla \n")
    print(f"Dato buscado en {tablas[0]}\n")
    print(f"{getSingle(resource, tablas[0],{ 'sensor_id': 'SNS-TEMP-001', 'timestamp': '2026-11-17T08:30:00Z' })['Item']}\n")
    print(f"Dato buscado en {tablas[1]}\n")
    print(f"{getSingle(resource, tablas[1], { 'espacio_id': 'ESP-COCINA-01', 'fecha_reserva': '2026-11-20' })['Item']}\n")
    print(f"Dato buscado en {tablas[2]}\n")
    print(f"{getSingle(resource, tablas[2], { 'incidencia_id': 'INC-2026-001' })['Item']}\n")

def ejer4():
    print(f"\n\n Ejercicio: Actualizar un registro de cada tabla \n")
    #LECTURAS_SENSORES
    print(f"Registro antiguo de {tablas[0]} \n")
    print(f"{getSingle(resource, tablas[0],{ 'sensor_id': 'SNS-TEMP-001', 'timestamp': '2026-11-17T08:30:00Z' })['Item']}\n")
    print(f"Registro nuevo \n")
    print(f"{updSingle(resource, tablas[0],{ 'sensor_id': 'SNS-TEMP-001', 'timestamp': '2026-11-17T08:30:00Z' }, 'SET valor = :v, alerta = :a', { ':v': Decimal('23.8'), ':a': True })}")
    #RESERVAS_ESPACIOS
    print(f"Registro antiguo de {tablas[1]} \n")
    print(f"{getSingle(resource, tablas[1], { 'espacio_id': 'ESP-COCINA-01', 'fecha_reserva': '2026-11-20' })['Item']}\n")
    print(f"Registro nuevo \n")
    print(f"{updSingle(resource, tablas[1],{ 'espacio_id': 'ESP-COCINA-01', 'fecha_reserva': '2026-11-20' }, 'SET estado_reserva = :est, num_asistentes = :num', { ':est': 'COMPLETADA', ':num': 15 })}")
    #INCIDENCIAS_CONVIVENCIA
    print(f"Registro antiguo de {tablas[2]} \n")
    print(f"{getSingle(resource, tablas[2], { 'incidencia_id': 'INC-2026-001' })['Item']}\n")
    print(f"Registro nuevo \n")
    print(f"{updSingle(resource, tablas[2],{ 'incidencia_id': 'INC-2026-001' }, 'SET estado = :est, prioridad = :prio', { ':est': 'CERRADA', ':prio': 'ALTA' })}")

def ejer5():
    print(f"\n\n Ejercicio: Eliminar un registro de cada tabla \n")
    #LECTURAS_SENSORES
    print(f"Se va a eliminar el registro ( 'sensor_id': 'SNS-TEMP-001', 'timestamp': '2026-11-17T08:30:00Z' )\n")
    print(f"Registro eliminado, valores antiguos del registro: {delSingle( resource, tablas[0], { 'sensor_id': 'SNS-TEMP-001', 'timestamp': '2026-11-17T08:30:00Z' } )} ")
    #RESERVAS_ESPACIOS
    print(f"Se va a eliminar el registro ( 'espacio_id': 'ESP-COCINA-01', 'fecha_reserva': '2026-11-20' ) \n")
    print(f"Registro eliminado, valores antiguos del registro: {delSingle( resource, tablas[1], { 'espacio_id': 'ESP-COCINA-01', 'fecha_reserva': '2026-11-20' } )}")
    #INCIDENCIAS_CONVIVENCIA
    print(f"Se va a eliminar el registro ( 'incidencia_id': 'INC-2026-001' )\n")
    print(f"Registro eliminado, valores antiguos del registro: {delSingle( resource, tablas[2], { 'incidencia_id': 'INC-2026-001' } )}")

def ejer6():
    print(f"\n\nEjercicio : Obtener todos los registros de cada tabla \n")
    print(f"\n\nRegistros de la tabla 'lectura_sensores': \n{getAllD(resource, tablas[0])["Items"]}")
    print(f"\n\nRegistros de la tabla 'reservas_espacios': \n{getAllD(resource, tablas[1])["Items"]}")
    print(f"\n\nRegistros de la tabla 'incidencias_convivencia': \n{getAllD(resource, tablas[2])["Items"]}")

def ejer7():
    print(f"\n\nEjercicio: Obtener una conjunto de registros de un filtrado de cada tabla usando el scan. En la global utilizar el índice global para ello.\n")
    print(f"1. Filtrado en 'lecturas_sensores' (alerta = True)")
    print(scanFilter( resource, tablas[0], filtro_expresion="alerta = :a", valores_expresion={':a': True} )) 
    print(f"2. Filtrado en 'reservas_espacios' (estado_reserva = 'PENDIENTE')") 
    print(scanFilter( resource, tablas[1], filtro_expresion="estado_reserva = :est", valores_expresion={':est': 'PENDIENTE'} )) 
    print(f"3. Filtrado en 'incidencias_convivencia' usando el GSI ('GSI-ResidenteIncidencias' y prioridad = 'ALTA')") 
    print(scanFilter( resource, tablas[2], filtro_expresion="prioridad = :prio", valores_expresion={':prio': 'ALTA'}, nombre_indice='GSI-ResidenteIncidencias' ))

def ejer8():
    # 1. Tabla 'lecturas_sensores' (Condicional directa con PK + SK) 
    delConditional(
        resource, 
        'lecturas_sensores', 
        clave_busqueda={'sensor_id': 'SNS-CO2-002', 'timestamp': '2026-11-17T08:31:00Z'}, 
        condicion_expresion="alerta = :a", 
        valores_expresion={':a': True} ) 
    # 2. Tabla 'reservas_espacios' (Condicional directa con PK + SK) 
    delConditional( 
        resource, 
        'reservas_espacios', 
        clave_busqueda={'espacio_id': 'ESP-COCINA-01', 'fecha_reserva': '2026-11-22'}, 
        condicion_expresion="estado_reserva = :est", 
        valores_expresion={':est': 'PENDIENTE'} ) 
    # 3. Tabla 'incidencias_convivencia' (Búsqueda por GSI y eliminación) 
    delConditional( 
        resource, 
        'incidencias_convivencia', 
        nombre_indice='GSI-ResidenteIncidencias', 
        condicion_expresion="residente_id = :rid", 
        valores_expresion={':rid': 'RES-1039'} )

def ejer9():
    print("\nEjercicio 9: Obtener registros aplicando varios filtros en cada tabla")

    print("\n1. lecturas_sensores: alerta=True y unidad='ppm'")
    print(scanMultiFilter(
        resource,
        tablas[0],
        Attr('alerta').eq(True) & Attr('unidad').eq('ppm')
    ))

    print("\n2. reservas_espacios: estado_reserva='PENDIENTE' y num_asistentes >= 5")
    print(scanMultiFilter(
        resource,
        tablas[1],
        Attr('estado_reserva').eq('PENDIENTE') & Attr('num_asistentes').gte(5)
    ))

    print("\n3. incidencias_convivencia: estado='PENDIENTE' y prioridad='BAJA'")
    print(scanMultiFilter(
        resource,
        tablas[2],
        Attr('estado').eq('PENDIENTE') & Attr('prioridad').eq('BAJA'),
        nombre_indice='GSI-ResidenteIncidencias'
    ))

def ejer10():
    print("\nEjercicio 10: Consultar cada tabla mediante PartiQL")
    query = 'SELECT * FROM "lecturas_sensores" WHERE alerta = ? AND unidad = ?'
    params = [{'BOOL': True}, {'S': 'ppm'}]
    print(f"\n1. lecturas_sensores: {query}  donde {params}")
    print(partiqlQuery(
        dynamodb,
        query,
        params
    ))
    query = 'SELECT * FROM "reservas_espacios" WHERE estado_reserva = ? AND num_asistentes >= ?'
    params = [{'S': 'PENDIENTE'}, {'N': '5'}]
    print(f"\n2. reservas_espacios: {query}  donde {params}")
    print(partiqlQuery(
        dynamodb,
        query,
        params
    ))
    query = 'SELECT * FROM "incidencias_convivencia" WHERE estado = ? AND prioridad = ?'
    params = [{'S': 'PENDIENTE'}, {'S': 'BAJA'}]
    print(f"\n3. incidencias_convivencia: {query}  donde {params}")
    print(partiqlQuery(
        dynamodb,
        query,
        params
    ))

#EJERCICIOS RDS
def ejer1RDS():
    print("\n\nEjercicio 1 RDS: Crear instancia MariaDB y base de datos")

    db_instance_id = os.getenv("DB_INSTANCE_IDENTIFIER", "cohousingdb")
    print(f"\nCreando la instancia RDS: {db_instance_id} (esto puede tardar unos minutos)")

    crearDBRds(rds)
    waiter = rds.get_waiter("db_instance_available")
    waiter.wait(DBInstanceIdentifier=db_instance_id)

    info = rds.describe_db_instances(DBInstanceIdentifier=db_instance_id)
    print(f"Instancia RDS creada: {info['DBInstances'][0]['DBInstanceIdentifier']}, RECUERDA HABILITAR LA IPV4")

    global endpointRDS
    endpointRDS = info["DBInstances"][0]["Endpoint"]["Address"]


def ejer2RDS():
    print("\n\nEjercicio 2 RDS: Crear las tablas e insertar tres datos en cada una")

    if not endpointRDS:
        raise RuntimeError("No hay endpoint RDS. Ejecuta primero ejer1RDS().")

    db_name = os.getenv("DB_NAME", "cohousingDB")

    config = {
        "user": os.getenv("DB_USER"),
        "password": os.getenv("DB_PASSWORD"),
        "host": endpointRDS,
        "port": 3306,
        "connection_timeout": 10,
    }

    cnx = mysql.connector.connect(**config)
    cursor = cnx.cursor(dictionary=True)

    try:
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS `{db_name}`")
        cursor.execute(f"USE `{db_name}`")

        print("\nTabla: lecturas_sensores")
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS lecturas_sensores (
                sensor_id VARCHAR(50) NOT NULL,
                `timestamp` VARCHAR(30) NOT NULL,
                valor DECIMAL(10, 2),
                unidad VARCHAR(20) NOT NULL,
                humedad_pct INT,
                nivel_bateria_pct INT,
                alerta BOOLEAN NOT NULL DEFAULT FALSE,
                mensaje_alerta VARCHAR(255),
                PRIMARY KEY (sensor_id, `timestamp`)
            ) ENGINE=InnoDB
        """)
        cursor.executemany("""
            INSERT IGNORE INTO lecturas_sensores
            (sensor_id, `timestamp`, valor, unidad, humedad_pct,
             nivel_bateria_pct, alerta, mensaje_alerta)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """, [
            (
                dato["sensor_id"], dato["timestamp"], dato.get("valor"),
                dato["unidad"], dato.get("humedad_pct"),
                dato.get("nivel_bateria_pct"), dato["alerta"],
                dato.get("mensaje_alerta")
            )
            for dato in datos_lecturas_sensores
        ])
        print(f"Resultado: {cursor.rowcount} filas insertadas o ignoradas.")

        print("\nTabla: reservas_espacios")
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS reservas_espacios (
                espacio_id VARCHAR(50) NOT NULL,
                fecha_reserva DATE NOT NULL,
                estado_reserva VARCHAR(30) NOT NULL,
                reserva_id VARCHAR(50) NOT NULL,
                residente_id VARCHAR(50) NOT NULL,
                hora_inicio TIME NOT NULL,
                hora_fin TIME NOT NULL,
                motivo VARCHAR(255),
                num_asistentes INT NOT NULL,
                PRIMARY KEY (reserva_id)
            ) ENGINE=InnoDB
        """)
        cursor.executemany("""
            INSERT IGNORE INTO reservas_espacios
            (espacio_id, fecha_reserva, estado_reserva, reserva_id,
             residente_id, hora_inicio, hora_fin, motivo, num_asistentes)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, [
            (
                dato["espacio_id"], dato["fecha_reserva"],
                dato["estado_reserva"], dato["reserva_id"],
                dato["residente_id"], dato["hora_inicio"],
                dato["hora_fin"], dato["motivo"], dato["num_asistentes"]
            )
            for dato in datos_reservas_espacios
        ])
        print(f"Resultado: {cursor.rowcount} filas insertadas o ignoradas.")

        print("\nTabla: incidencias_convivencia")
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS incidencias_convivencia (
                incidencia_id VARCHAR(50) NOT NULL PRIMARY KEY,
                residente_id VARCHAR(50) NOT NULL,
                fecha_creacion VARCHAR(30) NOT NULL,
                titulo VARCHAR(255) NOT NULL,
                descripcion TEXT,
                categoria VARCHAR(50),
                estado VARCHAR(30) NOT NULL,
                prioridad VARCHAR(20) NOT NULL
            ) ENGINE=InnoDB
        """)
        cursor.executemany("""
            INSERT IGNORE INTO incidencias_convivencia
            (incidencia_id, residente_id, fecha_creacion, titulo,
             descripcion, categoria, estado, prioridad)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """, [
            (
                dato["incidencia_id"], dato["residente_id"],
                dato["fecha_creacion"], dato["titulo"],
                dato["descripcion"], dato["categoria"],
                dato["estado"], dato["prioridad"]
            )
            for dato in datos_incidencias_convivencia
        ])
        print(f"Resultado: {cursor.rowcount} filas insertadas o ignoradas.")

        cnx.commit()
    finally:
        cursor.close()
        cnx.close()

def ejer3RDS():
    print("\nEjercicio 3 RDS: realizar tres consultas y mostrar resultados en JSON")

    if not endpointRDS:
        raise RuntimeError("No hay endpoint RDS. Ejecuta primero ejer1RDS().")

    db_name = os.getenv("DB_NAME", "cohousingDB")

    cnx = mysql.connector.connect(
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=endpointRDS,
        port=3306,
        database=db_name,
        connection_timeout=10
    )
    cursor = cnx.cursor(dictionary=True)

    try:
        consultas = {
            "sensores_con_alerta": """
                SELECT * FROM lecturas_sensores
                WHERE alerta = TRUE
            """,
            "reservas_confirmadas": """
                SELECT * FROM reservas_espacios
                WHERE estado_reserva = 'CONFIRMADA'
            """,
            "incidencias_prioridad_alta": """
                SELECT * FROM incidencias_convivencia
                WHERE prioridad = 'ALTA'
            """
        }

        resultados = {}
        for nombre, consulta in consultas.items():
            cursor.execute(consulta)
            resultados[nombre] = cursor.fetchall()

        print(json.dumps(resultados, ensure_ascii=False, indent=4, default=str))
    finally:
        cursor.close()
        cnx.close()
#MAIN
if __name__ == "__main__":
    print("\n\nEJERCICIOS EN DYNAMODB\n")
    ejer1()
    ejer2()
    ejer3()
    ejer4()
    ejer5()
    ejer6()
    ejer7()
    ejer8()
    print(f"Se insertaran los tres registros de nuevo en la base de datos")
    ejer2()
    ejer9()
    ejer10()
    print(f"\n\nEJERCICIOS EN RDS\n")
    ejer1RDS()
    ejer2RDS()
    ejer3RDS()


    #Cierre del cliente dynamo
    dynamodb.close()
    rds.close()
