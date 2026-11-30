from pymongo import MongoClient
from dotenv import load_dotenv
import os
load_dotenv()

usuario= os.getenv("USUARIO_MONGODB")
password = os.getenv("PASSWORD_MONGODB")
cluster= os.getenv("CLUSTER_MONGODB")
dominio= os.getenv("DOMINIO_MONGODB")
cliente = None

def crearConexion():
    global cliente
    if not cliente:
        cliente = MongoClient('mongodb+srv://'+usuario+':'+password+'@'+cluster+'.'+dominio+'.mongodb.net/?retryWrites=true&w=majority&appName='+cluster)
    try:
        cliente.admin.command('ping')
        print("Cliente conectado")
        return cliente
    except Exception as e:
        print(e)