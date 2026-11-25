def crearBD(cliente, nombre_bd, nombre_col):
    baseDatos = cliente[nombre_bd]
    coleccion = baseDatos[nombre_col]
    return coleccion
