from botocore.exceptions import ClientError
import os
import pymysql


#DYNAMODB
def putD(resource, nombre_tabla, datos): # Inserta datos en la tabla
    try:
        tabla = resource.Table(nombre_tabla)
        for item in datos:
            tabla.put_item(Item=item)
        print(f"Datos insertados en {nombre_tabla}")
    except ClientError as e:
        print(f"Hubo un error al insertar los datos en {nombre_tabla} : {e}")

def getAllD(resource, nombre_tabla): # Busca todos los datos de la tabla
    try:
        tabla = resource.Table(nombre_tabla)
        respuesta = tabla.scan()
        return respuesta
    except ClientError as e:
        print(f"Hubo un error al leer los datos en {nombre_tabla} : {e}")

def getSingle(resource, nombre_tabla, clave_busqueda): # Busca un dato en concreto de la tabla
    try:
        tabla = resource.Table(nombre_tabla)
        respuesta = tabla.get_item(Key=clave_busqueda)
        return respuesta
    except ClientError as e:
        print(f"Hubo un error al leer los datos en {nombre_tabla} : {e}")

def scanFilter(resource, nombre_tabla, filtro_expresion=None, valores_expresion=None, nombre_indice=None): 
    try: 
        tabla = resource.Table(nombre_tabla) 
        # Construir los argumentos dinámicamente para el scan 
        kwargs = {} 
        if nombre_indice: 
            kwargs['IndexName'] = nombre_indice 
        if filtro_expresion and valores_expresion:
            kwargs['FilterExpression'] = filtro_expresion 
            kwargs['ExpressionAttributeValues'] = valores_expresion 
            respuesta = tabla.scan(**kwargs) 
            return respuesta.get('Items') 
    except ClientError as e: 
        print(f"Hubo un error al leer los datos en {nombre_tabla} : {e}") 

def updSingle(resource, nombre_tabla, clave_busqueda, upd_expresion, datos): # Actualiza un dato en concreto de la tabla
    try:
        tabla = resource.Table(nombre_tabla)
        respuesta = tabla.update_item(
            Key=clave_busqueda,
            UpdateExpression=upd_expresion,
            ExpressionAttributeValues=datos,
            ReturnValues='UPDATED_NEW'
        )
        return respuesta.get('Attributes')
    except ClientError as e:
        print(f"Hubo un error al leer los datos en {nombre_tabla} : {e}")

def delSingle(resource, nombre_tabla, clave_busqueda): # Borra un dato en concreto de la tabla
    try:
        tabla = resource.Table(nombre_tabla)
        respuesta = tabla.delete_item(
            Key=clave_busqueda,
            ReturnValues='ALL_OLD'
        )
        return respuesta.get('Attributes')
    except ClientError as e:
        print(f"Hubo un error al eliminar los datos en {nombre_tabla} : {e}")
            
def delConditional(resource, nombre_tabla, clave_busqueda=None, condicion_expresion=None, valores_expresion=None, nombre_indice=None): 
    try: 
        tabla = resource.Table(nombre_tabla) 
        # CASO 1: Eliminación utilizando un Índice Global (GSI) 
        if nombre_indice: 
            kwargs = { 
                'IndexName': nombre_indice, 
                'KeyConditionExpression': condicion_expresion, 
                'ExpressionAttributeValues': valores_expresion 
            } 
            res_query = tabla.query(**kwargs) 
            items = res_query.get('Items', []) 
            if not items: 
                print(f"No se encontraron elementos en el índice '{nombre_indice}' para {nombre_tabla}.") 
                return [] 
            # Obtener claves primarias de la tabla principal 
            nombres_claves = [k['AttributeName'] for k in tabla.key_schema] 
            eliminados = [] 
            for item in items: 
                pk_dict = {k: item[k] for k in nombres_claves} 
            res_del = tabla.delete_item(Key=pk_dict, ReturnValues='ALL_OLD') 
            if 'Attributes' in res_del: 
                eliminados.append(res_del['Attributes']) 
                print(f" Eliminados {len(eliminados)} registros en {nombre_tabla} usando el índice {nombre_indice}.") 
                print(eliminados)
                return eliminados
        else: 
            if not clave_busqueda: 
                raise ValueError("Se requiere 'clave_busqueda' para la eliminación condicional directa.") 
            kwargs = {
                'Key': clave_busqueda, 
                'ReturnValues': 'ALL_OLD'} 
            if condicion_expresion and valores_expresion: 
                kwargs['ConditionExpression'] = condicion_expresion 
                kwargs['ExpressionAttributeValues'] = valores_expresion 
                respuesta = tabla.delete_item(**kwargs) 
                print(f"Elemento eliminado en {nombre_tabla}:", respuesta.get('Attributes')) 
                return respuesta.get('Attributes') 
    except ClientError as e: 
        if e.response['Error']['Code'] == 'ConditionalCheckFailedException': 
            print(f"La condición no se cumplió en {nombre_tabla}. El registro NO se eliminó.") 
        else: 
            print(f"Error al eliminar en {nombre_tabla}: {e.response['Error']['Message']}") 
            return None

def scanMultiFilter(resource, nombre_tabla, filtro_expresion, nombre_indice=None):
    try:
        tabla = resource.Table(nombre_tabla)
        kwargs = {'FilterExpression': filtro_expresion}

        if nombre_indice:
            kwargs['IndexName'] = nombre_indice

        respuesta = tabla.scan(**kwargs)
        items = respuesta.get('Items', [])

        while 'LastEvaluatedKey' in respuesta:
            kwargs_paginado = kwargs.copy()
            kwargs_paginado['ExclusiveStartKey'] = respuesta['LastEvaluatedKey']
            respuesta = tabla.scan(**kwargs_paginado)
            items.extend(respuesta.get('Items', []))

        return items
    except ClientError as e:
        print(f"Hubo un error al leer los datos en {nombre_tabla}: {e}")


def partiqlQuery(dynamodb, statement, parameters):
    respuesta = dynamodb.execute_statement(
        Statement=statement,
        Parameters=parameters
    )
    return respuesta.get('Items', [])

#RDS
def crearDBRds(rds, security_group_ids=None):
    try:
        params = {
            "DBInstanceIdentifier": os.getenv("DB_INSTANCE_IDENTIFIER", "cohousingdb"),
            "AllocatedStorage": 20,
            "DBInstanceClass": "db.t4g.micro",
            "Engine": "mariadb",
            "MasterUsername": os.getenv("DB_USER"),
            "MasterUserPassword": os.getenv("DB_PASSWORD"),
            "PubliclyAccessible": True,
        }
        if security_group_ids:
            params["VpcSecurityGroupIds"] = security_group_ids

        rds.create_db_instance(**params)
    except ClientError as e:
        if e.response["Error"]["Code"] == "DBInstanceAlreadyExists":
            print("La instancia RDS ya existe")
        else:
            print(f"Hubo un error al crear la instancia RDS: {e}")