import redis

def conexion():
    conexionRedis = redis.ConnectionPool(host='localhost', port=6379, db=0, decode_responses=True)
    baseDatosRedis = redis.Redis(connection_pool=conexionRedis)
    return baseDatosRedis

#baseDatosRedis = conexion()
#AÑADIR
#baseDatosRedis.set('libro_1', 'Quijote')
#baseDatosRedis.set('libro_2', 'Hamlet', ex=10)
#baseDatosRedis.set('libro_3', 'Todas las noches, todas las ciudades')
#baseDatosRedis.set('libro_4', 'La hipótesis más peligrosa')
#baseDatosRedis.set('libro_5', 'El hombre ideal')
#baseDatosRedis.set('libro_6', 'Patria')
#baseDatosRedis.set("comic_1","Mortadelo y Filemón")
#baseDatosRedis.set("comic_2","Superman")

#TRAER
#print(baseDatosRedis.get("libro_1"))
#print(baseDatosRedis.get("libro_2"))

#ACTUALIZAR
#baseDatosRedis.set("libro_1","El señor de los anillos") 
#print(baseDatosRedis.get('libro_1'))

#BORRAR
#baseDatosRedis.delete("libro_1")
#baseDatosRedis.delete("libro_2")

#OBTENER KEYS(Busqueda por clave)
#print("Los Libros:")
#for clave in baseDatosRedis.scan_iter('libro*'):
#    print(clave," ",baseDatosRedis.get(clave))
    
#print("Los Comics:")   
#for clave in baseDatosRedis.scan_iter('comic*'):
#   print(clave," ",baseDatosRedis.get(clave))

#JSON
#Uno a uno
#res1 = baseDatosRedis.json().set("usuarios:1", "$", {"nombre": "Jorge", "apellido": "Baron", "edad": 37})
#res2 = baseDatosRedis.json().set("usuarios:2", "$", {"nombre": "Lucía", "apellido": "Benitez", "edad": 24})

#Por array
#baseDatosRedis.json().set("usuarios_array", "$", [])
#res3 = baseDatosRedis.json().arrappend("usuarios_array", "$", {"nombre": "Pepe", "apellido": "Sanchez", "edad": 45})
#res4 = baseDatosRedis.json().arrappend("usuarios_array", "$", {"nombre": "Calisto", "apellido": "Melibea", "edad": 67})

#Filtro
#print("Menor de 50")
#res1 = baseDatosRedis.json().get("usuarios_array", '$[?(@.edad < 50)]')
#print(res1)
#print("Por nombre")
#res2 = baseDatosRedis.json().get("usuarios_array", '$[?(@.nombre == "Pepe")]')
#print(res2)

