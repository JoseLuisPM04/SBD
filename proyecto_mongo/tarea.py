from crud import crearBD
from conexion import crearConexion

datos= {"nombre" : "selu", "edad": "21"}
libros = [
   { "titulo": "Cien Años de Soledad", "paginas": 417, "precio": 19.99,"disponible": True },
   { "titulo": "1984", "paginas": 328, "precio": 14.50, "disponible": False },
   { "titulo": "Don Quijote de la Mancha", "paginas": 1072, "precio": 24.99, "disponible": True },
   { "titulo": "El Principito", "paginas": 96, "precio": 7.99, "disponible": False }
]
col = None
librosColeccion = None
cliente = crearConexion()

def createDBP(cd, datos):
    global cliente
    col = crearBD(cliente, "Pueba2", "Prueba2")
    if cd:
        col.insert_one(datos)

def createDBL(cd, libros):
    global librosColeccion
    librosColeccion = crearBD(cliente, "libreria", "libros")
    if cd:
        librosColeccion.insert_many(libros)
def selectYQuerys():
    #Obtenemos el primero libro que encontremos
    libro = librosColeccion.find_one()
    print(libro)

    #Obtenermos varios libros
    libros = librosColeccion.find()
    for l in libros:
        print(l)

    #Obtenemos libros pero no el campo id
    libros2 = librosColeccion.find({},{ "_id": 0, "titulo": 1, "paginas": 1, "precio":1,"disponible":1 })
    for l in libros2:
        print(l)
        libros3 = librosColeccion.find({},{"paginas": 0,"precio":0})
    for l in libros3:
        print(l)
    #Si mezclamos 1 y 0, sólo podemos poner 0 en un campo
    miquery = { "precio": 19.99 } 
    print("QUERYS")

    librosQ = librosColeccion.find(miquery) 
    for l in librosQ:
        print(l)
    miquery = { "precio":  { "$gt": 19 } }

    librosQ = librosColeccion.find(miquery)
    for l in librosQ:
            print(l)
    miquery = { "titulo":  { "$regex": "^D" } }

    librosQ = librosColeccion.find(miquery)
    for l in librosQ:
            print(l)

def opL():
    print("Listado de libros con expresion AND")
    librosO = librosColeccion.find(
        {   "$and" : [
                { "paginas" : {"$lt": 400 }},
                { "precio" : { "$gt":7} } 
            ] 
        } 
    )
    for l in librosO:
        print(l)
    print("Listado de libros con expresión OR")

    librosO = librosColeccion.find(
        {   "$or" : [
                { "paginas" : {"$lt": 400 }},
                { "precio" : { "$gt":7} }
            ]
        }
    )
    for l in librosO:
        print(l)
    print("Listado de libros filtrados con NOR")
    librosO = librosColeccion.find(
        {    "$nor" : [
                { "paginas" : {"$lt": 400 }},
                { "precio" : { "$gt":7} }
            ]
        }
    )
    for l in librosO:
        print(l)

    print("Listado de libros filtrados con NOT")
    librosO = librosColeccion.find(
        {   "paginas" :  { "$not" : {"$lt": 400 }}
        }
    )
    for l in librosO:
        print(l)

def ordenar():
    print("Listado de libros ordenados titulo Ascendente")

    librosOr = librosColeccion.find().sort("titulo")
    for l in librosOr:
        print(l)
    print("Listado de libros ordenados por precio descendente")

    librosOr = librosColeccion.find().sort("precio",-1)
    for l in librosOr:
        print(l)
    print("Listado de libros filtrados por precio y ordenados por número de Páginas")

    librosOr = librosColeccion.find({ "precio":  { "$lt": 20 } }).sort("paginas")
    for l in librosOr:
        print(l)

def delete():
    miquery = { "titulo": "Cien Años de Soledad" }

    resultado = librosColeccion.delete_one(miquery)

    print(resultado.deleted_count, " documento eliminado.")

    myquery = { "titulo": {"$regex": "^E"} }

    resultado = librosColeccion.delete_many(myquery)

    print(resultado.deleted_count, " documentos eliminados.")

def update():
    miquery = { "precio": 14.5 }
    nuevosValores = { "$set": { "precio": 10.99 } }

    resultado = librosColeccion.update_one(miquery, nuevosValores)
    print(resultado)
    miquery = { "titulo": "1984" }
    nuevosValores = { "$set": { "titulo": "Reina Roja" } }

    resultado = librosColeccion.update_many(miquery, nuevosValores)
    print(resultado)



createDBP(False, datos)
createDBL(True, libros)
selectYQuerys()
opL()
ordenar()
delete()
update()
resutl = librosColeccion.drop()
cliente.close()
