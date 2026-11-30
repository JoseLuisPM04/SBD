def crearBD(cliente, nombre_bd, nombre_col):
    baseDatos = cliente[nombre_bd]
    coleccion = baseDatos[nombre_col]
    return coleccion

def countD(col):
    print(col.count_documents({}))

def insertOne(nombre_col, datos):
    try:
        nombre_col.insert_one(datos)
    except Exception as e:
        print(f"Ocurrio un problema: {e}")