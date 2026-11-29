import json
import os
from datetime import date, datetime, time
from decimal import Decimal
from pathlib import Path
from datetime import date, datetime, time, timedelta

import mysql.connector
from boto3.dynamodb.conditions import Attr

from sesion import getClientRDS, getResourceDynamoDB


def obtener_todos_filtrados(tabla, filtro):
    resultados = []
    respuesta = tabla.scan(FilterExpression=filtro)
    resultados.extend(respuesta.get("Items", []))

    while "LastEvaluatedKey" in respuesta:
        respuesta = tabla.scan(
            FilterExpression=filtro,
            ExclusiveStartKey=respuesta["LastEvaluatedKey"]
        )
        resultados.extend(respuesta.get("Items", []))

    return resultados


def convertir_a_json(valor):
    if isinstance(valor, Decimal):
        return int(valor) if valor == valor.to_integral_value() else float(valor)
    if isinstance(valor, (date, datetime, time)):
        return valor.isoformat()
    if isinstance(valor, timedelta):
        return str(valor)
    raise TypeError(f"Tipo no serializable en JSON: {type(valor).__name__}")


def main():
    dynamodb = getResourceDynamoDB()
    cliente_rds = getClientRDS()
    conexion = None
    cursor = None

    try:
        # Consultas DynamoDB con filtros
        resultados_dynamodb = {
            "lecturas_sensores": obtener_todos_filtrados(
                dynamodb.Table("lecturas_sensores"),
                Attr("alerta").eq(True)
            ),
            "reservas_espacios": obtener_todos_filtrados(
                dynamodb.Table("reservas_espacios"),
                Attr("estado_reserva").eq("CONFIRMADA")
                & Attr("num_asistentes").gte(10)
            ),
            "incidencias_convivencia": obtener_todos_filtrados(
                dynamodb.Table("incidencias_convivencia"),
                Attr("prioridad").eq("ALTA")
                & Attr("estado").eq("EN_REVISION")
            )
        }

        # Obtener el endpoint de la instancia RDS
        identificador = os.getenv("DB_INSTANCE_IDENTIFIER", "cohousingdb")
        instancia = cliente_rds.describe_db_instances(
            DBInstanceIdentifier=identificador
        )["DBInstances"][0]

        endpoint = instancia.get("Endpoint", {}).get("Address")
        if not endpoint:
            raise RuntimeError("La instancia RDS todavía no tiene un endpoint disponible.")

        # Conectar a MariaDB mediante TLS
        certificado = Path(__file__).resolve().parent.parent / "global-bundle.pem"
        conexion = mysql.connector.connect(
            host=endpoint,
            port=3306,
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME", "cohousingDB"),
            connection_timeout=10,
            ssl_ca=str(certificado),
            ssl_verify_cert=True,
            ssl_verify_identity=True
        )
        cursor = conexion.cursor(dictionary=True)

        consultas_rds = {
            "lecturas_sensores": (
                "SELECT * FROM lecturas_sensores WHERE alerta = TRUE",
                ()
            ),
            "reservas_espacios": (
                """SELECT * FROM reservas_espacios
                   WHERE estado_reserva = %s AND num_asistentes >= %s""",
                ("CONFIRMADA", 10)
            ),
            "incidencias_convivencia": (
                """SELECT * FROM incidencias_convivencia
                   WHERE prioridad = %s AND estado = %s""",
                ("ALTA", "EN_REVISION")
            )
        }

        resultados_rds = {}
        for nombre_tabla, (consulta, parametros) in consultas_rds.items():
            cursor.execute(consulta, parametros)
            resultados_rds[nombre_tabla] = cursor.fetchall()

        # Unir ambos conjuntos y guardar el archivo
        datos_unificados = {
            "dynamodb": resultados_dynamodb,
            "rds": resultados_rds
        }

        carpeta_salida = Path(__file__).resolve().parent / "consultas"
        carpeta_salida.mkdir(parents=True, exist_ok=True)
        archivo_salida = carpeta_salida / "datos_unificados.json"

        with archivo_salida.open("w", encoding="utf-8") as archivo:
            json.dump(
                datos_unificados,
                archivo,
                ensure_ascii=False,
                indent=4,
                default=convertir_a_json
            )

        print(f"JSON creado: {archivo_salida}")

    finally:
        if cursor:
            cursor.close()
        if conexion:
            conexion.close()
        cliente_rds.close()
        dynamodb.meta.client.close()


if __name__ == "__main__":
    main()