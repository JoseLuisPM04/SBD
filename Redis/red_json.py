from conectar import conexion

baseDatosRedis = conexion()
#Uno a uno
res1 = baseDatosRedis.json().set("usuarios:1", "$", {"nombre": "Jorge", "apellido": "Baron", "edad": 37})
res2 = baseDatosRedis.json().set("usuarios:2", "$", {"nombre": "Lucía", "apellido": "Benitez", "edad": 24})

#Por array
baseDatosRedis.json().set("usuarios_array", "$", [])
res3 = baseDatosRedis.json().arrappend("usuarios_array", "$", {"nombre": "Pepe", "apellido": "Sanchez", "edad": 45})
res4 = baseDatosRedis.json().arrappend("usuarios_array", "$", {"nombre": "Calisto", "apellido": "Melibea", "edad": 67})

#Filtro
print("Menor de 50")
res1 = baseDatosRedis.json().get("usuarios_array", '$[?(@.edad < 50)]')
print(res1)
print("Por nombre")
res2 = baseDatosRedis.json().get("usuarios_array", '$[?(@.nombre == "Pepe")]')
print(res2)


baseDatosRedis.close()