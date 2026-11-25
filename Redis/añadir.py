from conectar import conexion

baseDatosRedis = conexion()

#AÑADIR
baseDatosRedis.set('libro_1', 'Quijote')
baseDatosRedis.set('libro_2', 'Hamlet', ex=10)
baseDatosRedis.set('libro_3', 'Todas las noches, todas las ciudades')
baseDatosRedis.set('libro_4', 'La hipótesis más peligrosa')
baseDatosRedis.set('libro_5', 'El hombre ideal')
baseDatosRedis.set('libro_6', 'Patria')
baseDatosRedis.set("comic_1","Mortadelo y Filemón")
baseDatosRedis.set("comic_2","Superman")

baseDatosRedis.close()