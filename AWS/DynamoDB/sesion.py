import boto3
from dotenv import load_dotenv
import os
load_dotenv()
session = None

def crearSesion():
    print("Intentando establecer conexion con aws")
    try:
        session = boto3.Session(
            aws_access_key_id=os.getenv("ACCESS_KEY"),
            aws_secret_access_key=os.getenv("SECRET_KEY"),
            aws_session_token=os.getenv("SESSION_TOKEN"),
            region_name=os.getenv("REGION")
        )
        if session:
            print("Conexion extablecida")
        return session
    except Exception as e:
        print(f"La conexion con aws falló {e}")

def getClientDynamoDB():
    global session
    if not session:
        session = crearSesion()
    return session.client('dynamodb')

def getResourceDynamoDB():
    global session
    if not session:
        session = crearSesion()
    return session.resource('dynamodb')

def getClientRDS():
    global session
    if not session:
        session = crearSesion()
    return session.client('rds')

