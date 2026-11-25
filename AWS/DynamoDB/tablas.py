from botocore.exceptions import ClientError

def comprobarTabla(dynamodb, nombre_tabla):
    try:
        dynamodb.describe_table(TableName=nombre_tabla)
        print(f"La tabla '{nombre_tabla}' existe. Eliminando...")
        dynamodb.delete_table(TableName=nombre_tabla) # OBLIGATORIO: Esperar a que AWS confirme la eliminación completa
        print(f"Esperando a que '{nombre_tabla}' sea eliminada del todo...")
        waiter_delete = dynamodb.get_waiter('table_not_exists')
        waiter_delete.wait(TableName=nombre_tabla)
        print(f" Tabla '{nombre_tabla}' eliminada.")
    except ClientError as e:
        if e.response['Error']['Code'] == 'ResourceNotFoundException':
            print(f"La tabla '{nombre_tabla}' no existía. Se creará directamente.")
        else:
            raise e

def crearTabla(dynamodb):
    print("Intentando crear las tablas en aws")
    try:
        # -------------------------------------------------------------
        #  1. Tabla SIN Índices: lecturas_sensores
        # -------------------------------------------------------------
        comprobarTabla(dynamodb=dynamodb, nombre_tabla='lecturas_sensores')
        print("Creando la tabla lectura_sensores sin indices")
        dynamodb.create_table(
            TableName='lecturas_sensores',
            AttributeDefinitions= [
                {'AttributeName': 'sensor_id', 'AttributeType': 'S'},
                {'AttributeName': 'timestamp', 'AttributeType': 'S'}
            ],
            KeySchema=[
                {'AttributeName': 'sensor_id', 'KeyType': 'HASH'}, # Partition Key
                {'AttributeName': 'timestamp', 'KeyType': 'RANGE'} # Sort Key
            ],
            ProvisionedThroughput={
                'ReadCapacityUnits': 5, #Numero de lecturas por segundo
                'WriteCapacityUnits': 5 #Numero de escrituras por segundo
            }
        )
        waiter = dynamodb.get_waiter('table_exists')
        waiter.wait(TableName = 'lecturas_sensores')
        # -------------------------------------------------------------
        # 2. Tabla CON LSI (Local Secondary Index): reservas_espacios
        # -------------------------------------------------------------
        print(f"Lectrua sensores creada,\n{dynamodb.describe_table(TableName='lecturas_sensores')}\n \n " )
        comprobarTabla(dynamodb=dynamodb, nombre_tabla='reservas_espacios')
        print(f"Creando la tabla reservas_espacios con indice local")
        dynamodb.create_table(
            TableName='reservas_espacios',
            AttributeDefinitions=[
                {'AttributeName': 'espacio_id', 'AttributeType': 'S'},
                {'AttributeName': 'fecha_reserva', 'AttributeType': 'S'},
                {'AttributeName': 'estado_reserva', 'AttributeType': 'S'}
            ],
            KeySchema=[
                {'AttributeName': 'espacio_id', 'KeyType': 'HASH'},
                {'AttributeName': 'fecha_reserva', 'KeyType': 'RANGE'}
            ],
            LocalSecondaryIndexes=[ {
                'IndexName': 'LSI-EstadoReserva', #Indice local
                'KeySchema': [
                    {'AttributeName': 'espacio_id', 'KeyType': 'HASH'},
                    {'AttributeName': 'estado_reserva', 'KeyType': 'RANGE'}
                ],
                'Projection': {'ProjectionType': 'ALL'} }
            ],
            ProvisionedThroughput={
                'ReadCapacityUnits': 5,
                'WriteCapacityUnits': 5
            }
        )
        waiter.wait(TableName = 'reservas_espacios')
        # -------------------------------------------------------------
        # 3. Tabla CON GSI (Global Secondary Index): incidencias_convivencia
        # -------------------------------------------------------------
        print(f"Reservas espacios creada, \n{dynamodb.describe_table(TableName='reservas_espacios')} \n\n ")
        comprobarTabla(dynamodb=dynamodb, nombre_tabla='incidencias_convivencia')
        print(f"Creando la tabla incidencias_convivencia con indice local")
        dynamodb.create_table(
            TableName='incidencias_convivencia',
            AttributeDefinitions=[
                {'AttributeName': 'incidencia_id', 'AttributeType': 'S'},
                {'AttributeName': 'residente_id', 'AttributeType': 'S'}, # PK del GSI
                {'AttributeName': 'fecha_creacion', 'AttributeType': 'S'} # SK del GSI
            ],
            KeySchema=[
                {'AttributeName': 'incidencia_id', 'KeyType': 'HASH'} # PK principal
            ],
            GlobalSecondaryIndexes=[ {
                'IndexName': 'GSI-ResidenteIncidencias',
                'KeySchema': [
                    {'AttributeName': 'residente_id', 'KeyType': 'HASH'},
                    {'AttributeName': 'fecha_creacion', 'KeyType': 'RANGE'}
                ],
                'Projection': {'ProjectionType': 'ALL'}, # Al usar ProvisionedThroughput en la tabla, el GSI también lo requiere:
                'ProvisionedThroughput': {
                    'ReadCapacityUnits': 5,
                    'WriteCapacityUnits': 5
                    }
                }
            ],
            ProvisionedThroughput={
                'ReadCapacityUnits': 5,
                'WriteCapacityUnits': 5
            }
        )
        waiter.wait(TableName = 'incidencias_convivencia')
        print(f"Indidencias_convivencia creada, \n{dynamodb.describe_table(TableName='incidencias_convivencia')} \n\n")
        print("Todas las tablas creadas.")
    except ClientError as e:
        print(f"Error de AWS DynamoDB: {e.response['Error']['Message']}")
    except Exception as e:
        print(f"Error inesperado al intentar crear las tablas: {e}")