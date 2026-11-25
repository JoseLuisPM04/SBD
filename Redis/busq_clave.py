from conectar import conexion

baseDatosRedis = conexion()

#OBTENER KEYS
print("Los Libros:")
for clave in baseDatosRedis.scan_iter('libro*'):
    print(clave," ",baseDatosRedis.get(clave))
    
print("Los Comics:")   
for clave in baseDatosRedis.scan_iter('comic*'):
   print(clave," ",baseDatosRedis.get(clave))


baseDatosRedis.close()