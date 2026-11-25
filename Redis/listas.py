from conectar import conexion

baseDatosRedis = conexion()

baseDatosRedis.lpush("usuarios:hobbies", "futbol:1") 
baseDatosRedis.lpush("usuarios:hobbies", "tenis:2") 
baseDatosRedis.lpush("usuarios:hobbies", "rugby:2")

print(baseDatosRedis.lrange("usuarios:hobbies", 0, -1))


baseDatosRedis.close()
