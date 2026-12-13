def crearBD(cliente, nombre_bd, nombre_col):
    baseDatos = cliente[nombre_bd]
    coleccion = baseDatos[nombre_col]
    return coleccion

def countD(col):
    print(f"Número de documentos en {col.name}: {col.count_documents({})}")
