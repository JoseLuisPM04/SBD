from conexion import crearConexion
from crud import *

mongo = crearConexion()
bd= 'cohousingDB'
tablas= ['lectura_sensores', 'reservas_espacios', 'incidencias_convivencia']

colecciones = []
lec_col = crearBD(mongo, bd, tablas[0])
res_col = crearBD(mongo, bd, tablas[1]) 
inc_col = crearBD(mongo, bd, tablas[2])
colecciones.append(lec_col)
colecciones.append(res_col)
colecciones.append(inc_col)

atributos = { 
    tablas[0]: [ 
        "sensor_id", 
        "timestamp", 
        "tipo_sensor", 
        "espacio_id", 
        "valor", 
        "unidad", 
        "alerta" ], 
    tablas[1]: [ 
        "espacio_id", 
        "fecha_reserva",
        "residente_id", 
        "horario", 
        "estado_reserva", 
        "num_asistentes", 
        "equipamiento_solicitado" ], 
        tablas[2]: [ 
            "incidencia_id", 
            "residente_id", 
            "fecha_creacion", 
            "titulo", 
            "descripcion", 
            "categoria", 
            "prioridad", 
            "estado" ] 
}
registrosSimulados = { 
    tablas[0]: [ 
        { 
            "sensor_id": "SNS-TEMP-001", 
            "timestamp": "2026-11-17T08:30:00Z", 
            "tipo_sensor": "TEMPERATURA", 
            "espacio_id": "ESP-COCINA-01", 
            "valor": 23.8, "unidad": "ºC", 
            "alerta": True }, 
        { 
            "sensor_id": "SNS-HUM-002", 
            "timestamp": "2026-11-17T09:00:00Z", 
            "tipo_sensor": "HUMEDAD", 
            "espacio_id": "ESP-SALA-02", 
            "valor": 45.5, 
            "unidad": "%", 
            "alerta": False }, 
        { 
            "sensor_id": "SNS-CO2-003", 
            "timestamp": "2026-11-17T09:15:00Z", 
            "tipo_sensor": "CO2", 
            "espacio_id": "ESP-TALLER-01", 
            "valor": 1200, 
            "unidad": "ppm", 
            "alerta": True 
        } 
    ], 
    tablas[1]: [ 
        { 
            "espacio_id": "ESP-COCINA-01", 
            "fecha_reserva": "2026-11-20", 
            "residente_id": "RES-8842", 
            "horario": {"hora_inicio": "14:00", "hora_fin": "16:00"}, 
            "estado_reserva": "CONFIRMADA", 
            "num_asistentes": 15, 
            "equipamiento_solicitado": ["Proyector", "Menaje extra"] }, 
        { 
            "espacio_id": "ESP-SALA-02", 
            "fecha_reserva": "2026-11-21", 
            "residente_id": "RES-1039", 
            "horario": {"hora_inicio": "18:00", "hora_fin": "20:00"}, 
            "estado_reserva": "COMPLETADA", 
            "num_asistentes": 8, 
            "equipamiento_solicitado": ["Pizarra", "Sillas extra"] }, 
        { 
            "espacio_id": "ESP-TALLER-01", 
            "fecha_reserva": "2026-11-22", 
            "residente_id": "RES-5012", 
            "horario": {"hora_inicio": "10:00", "hora_fin": "12:00"}, 
            "estado_reserva": "CANCELADA", 
            "num_asistentes": 4, 
            "equipamiento_solicitado": [] 
        } 
    ], 
    tablas[2]: [ 
        { 
            "incidencia_id": "INC-2026-001", 
            "residente_id": "RES-1039", 
            "fecha_creacion": "2026-11-15T09:15:00Z", 
            "titulo": "Lavadora común averiada", 
            "descripcion": "La lavadora nº 2 muestra error de drenaje.", 
            "categoria": "EQUIPAMIENTO", 
            "prioridad": "ALTA", 
            "estado": "EN_PROCESO" }, 
        { 
            "incidencia_id": "INC-2026-002", 
            "residente_id": "RES-8842", 
            "fecha_creacion": "2026-11-16T14:30:00Z", 
            "titulo": "Fuga de agua en lavabo", 
            "descripcion": "Goteo constante en el baño del primer piso.", 
            "categoria": "FONTANERIA", 
            "prioridad": "MEDIA", 
            "estado": "PENDIENTE" }, 
        { 
            "incidencia_id": "INC-2026-003", 
            "residente_id": "RES-5012", 
            "fecha_creacion": "2026-11-17T11:00:00Z", 
            "titulo": "Ruido fuera de horario", 
            "descripcion": "Música elevada pasadas las 23:00 en la terraza.", 
            "categoria": "CONVIVENCIA", 
            "prioridad": "BAJA", 
            "estado": "RESUELTA" } 
    ] 
}
def crearRegistro():
    opcion = 1
    while opcion != 4:
        simular = input("Quieres que se añadan los que ya estan predeterminados en vez de añadira mano(SI/NO): ")
        if simular == "SI":
            opcion= input(f"1 - En cual coleccion quieres crear el registro:\n 1. {tablas[0]}\n 2. {tablas[1]} \n 3. {tablas[2]} \n 4. Salir \n Opcion : ")
            match opcion:
                case '1': 
                    countD(colecciones[0])
                    insertOne(colecciones[0], registrosSimulados[tablas[0]][0])
                    countD(colecciones[0])
                case '2':  
                    countD(colecciones[1])
                    insertOne(colecciones[1], registrosSimulados[tablas[1]][0])
                    countD(colecciones[1])
                case '3':  
                    countD(colecciones[2])
                    insertOne(colecciones[2], registrosSimulados[tablas[2]][0])
                    countD(colecciones[2])
                case '4': 
                    break
                case _: 
                    print(f"Opcion invalida, por favor intente de nuevo")

        else:
            opcion= input(f"1 - En cual coleccion quieres crear el registro:\n 1. {tablas[0]}\n 2. {tablas[1]} \n 3. {tablas[2]} \n 4. Salir \n Opcion : ")
            match opcion:
                case '1':
                    datos = {} 
                    atrr = atributos.get(tablas[0])
                    for campo in atrr:
                        datos[campo] = (input(campo+" : "))
                    print(datos)
                case '2': 
                    print(tablas[1])
                case '3': 
                    print(tablas[2])
                case '4': 
                    break
                case _: 
                    print(f"Opcion invalida, por favor intente de nuevo")

def crearRegistros():
    opcion = 1
    while opcion != 4:
        simular = input("Quieres que se añadan los que ya estan predeterminados en vez de añadira mano(SI/NO): ")
        if simular == "SI":
            opcion= input(f"2 - En cual coleccion quieres crear los registros:\n 1. {tablas[0]}\n 2. {tablas[1]} \n 3. {tablas[2]} \n 4. Salir \n Opcion : ")
            match opcion:
                case '1': 
                    print(tablas[0])
                case '2': 
                    print(tablas[1])
                case '3': 
                    print(tablas[2])
                case '4': 
                    break
                case _: 
                    print(f"Opcion invalida, por favor intente de nuevo")

        else:
            opcion= input(f"2 - En cual coleccion quieres crear los registros:\n 1. {tablas[0]}\n 2. {tablas[1]} \n 3. {tablas[2]} \n 4. Salir \n Opcion : ")
            match opcion:
                case '1': 
                    print(tablas[0])
                case '2': 
                    print(tablas[1])
                case '3': 
                    print(tablas[2])
                case '4': 
                    break
                case _: 
                    print(f"Opcion invalida, por favor intente de nuevo")

def actReg():
    opcion = 1
    while opcion != 4:
        opcion= input(f"3 - En cual coleccion quieres crear el registro:\n 1. {tablas[0]}\n 2. {tablas[1]} \n 3. {tablas[2]} \n 4. Salir \n Opcion : ")
        match opcion:
            case '1': 
                print(tablas[0])
            case '2': 
                print(tablas[1])
            case '3': 
                print(tablas[2])
            case '4': 
                break
            case _: 
                print(f"Opcion invalida, por favor intente de nuevo")

def actRegs():
    opcion = 1
    while opcion != 4:
        opcion= input(f"4 - En cual coleccion quieres crear el registro:\n 1. {tablas[0]}\n 2. {tablas[1]} \n 3. {tablas[2]} \n 4. Salir \n Opcion : ")
        match opcion:
            case '1': 
                print(tablas[0])
            case '2': 
                print(tablas[1])
            case '3': 
                print(tablas[2])
            case '4': 
                break
            case _: 
                print(f"Opcion invalida, por favor intente de nuevo")

def obtFilt():
    opcion = 1
    while opcion != 4:
        opcion= input(f"5 - En cual coleccion quieres crear el registro:\n 1. {tablas[0]}\n 2. {tablas[1]} \n 3. {tablas[2]} \n 4. Salir \n Opcion : ")
        match opcion:
            case '1': 
                print(tablas[0])
            case '2': 
                print(tablas[1])
            case '3': 
                print(tablas[2])
            case '4': 
                break
            case _: 
                print(f"Opcion invalida, por favor intente de nuevo")

def obtFilts():
    opcion = 1
    while opcion != 4:
        opcion= input(f"6 - En cual coleccion quieres crear el registro:\n 1. {tablas[0]}\n 2. {tablas[1]} \n 3. {tablas[2]} \n 4. Salir \n Opcion : ")
        match opcion:
            case '1': 
                print(tablas[0])
            case '2': 
                print(tablas[1])
            case '3': 
                print(tablas[2])
            case '4': 
                break
            case _: 
                print(f"Opcion invalida, por favor intente de nuevo")

def obtNoNull():
    opcion = 1
    while opcion != 4:
        opcion= input(f"7 - En cual coleccion quieres crear el registro:\n 1. {tablas[0]}\n 2. {tablas[1]} \n 3. {tablas[2]} \n 4. Salir \n Opcion : ")
        match opcion:
            case '1': 
                print(tablas[0])
            case '2': 
                print(tablas[1])
            case '3': 
                print(tablas[2])
            case '4': 
                break
            case _: 
                print(f"Opcion invalida, por favor intente de nuevo")

def obtNoAttr():
    opcion = 1
    while opcion != 4:
        opcion= input(f"8 -  En cual coleccion quieres crear el registro:\n 1. {tablas[0]}\n 2. {tablas[1]} \n 3. {tablas[2]} \n 4. Salir \n Opcion : ")
        match opcion:
            case '1': 
                print(tablas[0])
            case '2': 
                print(tablas[1])
            case '3': 
                print(tablas[2])
            case '4': 
                break
            case _: 
                print(f"Opcion invalida, por favor intente de nuevo")

def obtCoincList():
    opcion = 1
    while opcion != 4:
        opcion= input(f"9 -  En cual coleccion quieres crear el registro:\n 1. {tablas[0]}\n 2. {tablas[1]} \n 3. {tablas[2]} \n 4. Salir \n Opcion : ")
        match opcion:
            case '1': 
                print(tablas[0])
            case '2': 
                print(tablas[1])
            case '3': 
                print(tablas[2])
            case '4': 
                break
            case _: 
                print(f"Opcion invalida, por favor intente de nuevo")

def obtNumMay():
    opcion = 1
    while opcion != 4:
        opcion= input(f"10 -  En cual coleccion quieres crear el registro:\n 1. {tablas[0]}\n 2. {tablas[1]} \n 3. {tablas[2]} \n 4. Salir \n Opcion : ")
        match opcion:
            case '1': 
                print(tablas[0])
            case '2': 
                print(tablas[1])
            case '3': 
                print(tablas[2])
            case '4': 
                break
            case _: 
                print(f"Opcion invalida, por favor intente de nuevo")

def obtCondOR():
    opcion = 1
    while opcion != 4:
        opcion= input(f"11 -  En cual coleccion quieres crear el registro:\n 1. {tablas[0]}\n 2. {tablas[1]} \n 3. {tablas[2]} \n 4. Salir \n Opcion : ")
        match opcion:
            case '1': 
                print(tablas[0])
            case '2': 
                print(tablas[1])
            case '3': 
                print(tablas[2])
            case '4': 
                break
            case _: 
                print(f"Opcion invalida, por favor intente de nuevo")

def obtNoCond():
    opcion = 1
    while opcion != 4:
        opcion= input(f"12 -  En cual coleccion quieres crear el registro:\n 1. {tablas[0]}\n 2. {tablas[1]} \n 3. {tablas[2]} \n 4. Salir \n Opcion : ")
        match opcion:
            case '1': 
                print(tablas[0])
            case '2': 
                print(tablas[1])
            case '3': 
                print(tablas[2])
            case '4': 
                break
            case _: 
                print(f"Opcion invalida, por favor intente de nuevo")

def delReg():
    opcion = 1
    while opcion != 4:
        opcion= input(f"13 -  En cual coleccion quieres crear el registro:\n 1. {tablas[0]}\n 2. {tablas[1]} \n 3. {tablas[2]} \n 4. Salir \n Opcion : ")
        match opcion:
            case '1': 
                print(tablas[0])
            case '2': 
                print(tablas[1])
            case '3': 
                print(tablas[2])
            case '4': 
                break
            case _: 
                print(f"Opcion invalida, por favor intente de nuevo")

def delRegs():
    opcion = 1
    while opcion != 4:
        opcion= input(f"14 -  En cual coleccion quieres crear el registro:\n 1. {tablas[0]}\n 2. {tablas[1]} \n 3. {tablas[2]} \n 4. Salir \n Opcion : ")
        match opcion:
            case '1': 
                print(tablas[0])
            case '2': 
                print(tablas[1])
            case '3': 
                print(tablas[2])
            case '4': 
                break
            case _: 
                print(f"Opcion invalida, por favor intente de nuevo")

def selAsc():
    opcion = 1
    while opcion != 4:
        opcion= input(f"15 -  En cual coleccion quieres crear el registro:\n 1. {tablas[0]}\n 2. {tablas[1]} \n 3. {tablas[2]} \n 4. Salir \n Opcion : ")
        match opcion:
            case '1': 
                print(tablas[0])
            case '2': 
                print(tablas[1])
            case '3': 
                print(tablas[2])
            case '4': 
                break
            case _: 
                print(f"Opcion invalida, por favor intente de nuevo")

def selDesc():
    opcion = 1
    while opcion != 4:
        opcion= input(f"16 -  En cual coleccion quieres crear el registro:\n 1. {tablas[0]}\n 2. {tablas[1]} \n 3. {tablas[2]} \n 4. Salir \n Opcion : ")
        match opcion:
            case '1': 
                print(tablas[0])
            case '2': 
                print(tablas[1])
            case '3': 
                print(tablas[2])
            case '4': 
                break
            case _: 
                print(f"Opcion invalida, por favor intente de nuevo")

def selLim10():
    opcion = 1
    while opcion != 4:
        opcion= input(f"17 -  En cual coleccion quieres crear el registro:\n 1. {tablas[0]}\n 2. {tablas[1]} \n 3. {tablas[2]} \n 4. Salir \n Opcion : ")
        match opcion:
            case '1': 
                print(tablas[0])
            case '2': 
                print(tablas[1])
            case '3': 
                print(tablas[2])
            case '4': 
                break
            case _: 
                print(f"Opcion invalida, por favor intente de nuevo")

def selExpr():
    opcion = 1
    while opcion != 4:
        opcion= input(f"18 -  En cual coleccion quieres crear el registro:\n 1. {tablas[0]}\n 2. {tablas[1]} \n 3. {tablas[2]} \n 4. Salir \n Opcion : ")
        match opcion:
            case '1': 
                print(tablas[0])
            case '2': 
                print(tablas[1])
            case '3': 
                print(tablas[2])
            case '4': 
                break
            case _: 
                print(f"Opcion invalida, por favor intente de nuevo")

def selArray():
    opcion = 1
    while opcion != 4:
        opcion= input(f"19 -  En cual coleccion quieres crear el registro:\n 1. {tablas[0]}\n 2. {tablas[1]} \n 3. {tablas[2]} \n 4. Salir \n Opcion : ")
        match opcion:
            case '1': 
                print(tablas[0])
            case '2': 
                print(tablas[1])
            case '3': 
                print(tablas[2])
            case '4': 
                break
            case _: 
                print(f"Opcion invalida, por favor intente de nuevo")

def selEvaNoRegex():
    opcion = 1
    while opcion != 4:
        opcion= input(f"20 -  En cual coleccion quieres crear el registro:\n 1. {tablas[0]}\n 2. {tablas[1]} \n 3. {tablas[2]} \n 4. Salir \n Opcion : ")
        match opcion:
            case '1': 
                print(tablas[0])
            case '2': 
                print(tablas[1])
            case '3': 
                print(tablas[2])
            case '4': 
                break
            case _: 
                print(f"Opcion invalida, por favor intente de nuevo")



def menu():
    print(f"1 - Inserta un registro en una Colección")
    print(f"2 - Insertar varios registros en una Coleccion")
    print(f"3 - Actualizar un registro de una Colección")
    print(f"4 - Actualizar varios registros en una Colección")
    print(f"5 - Obtener varios registros por un filtro de un atributo dentro de una Colección  ")
    print(f"6 - Obtener varios registros por un filtro por varios atributos dentro de una Colección  ")
    print(f"7 - Obtener todos los registros que no tengan valores nulos en un atributo dentro de una Colección   ")
    print(f"8 - Obtener todos los registros que no tengan un atributo en concreto dentro de una Colección")
    print(f"9 - Obtener todos los registros que tengan un valor que coincida con una lista de valores.  ")
    print(f"10 - Obtener todos los registros que tengan un atributo numérico y que su valor sea superior al especificado en el filtro.  ")
    print(f"11- Obtener todos los registros que cumpla una condición u otra ")
    print(f"12 - Obtener todos los registros que no cumplan una condición en concreto ")
    print(f"13 - Eliminar un registro de una Colección  ")
    print(f"14 - Eliminar varios registros de una Colección  ")
    print(f"15 - Realiza una búsqueda y ordenala de forma ascedente.   ")
    print(f"16 - Realiza una búsqueda y ordenala de forma descendente.   ")
    print(f"17 - Realiza una búsqueda que este limitada por 10 registros.  ") 
    print(f"18 - Realizar una operación que filtre por una expresión regular.") 
    print(f"19 - Realizar una operación que filtre con una operación de tipo Array ")
    print(f"20 - Realizar una operación que filtre con una operación de tipo Evaluation, que no sea regex. ")
    print(f"21 - Finalizar")

def main():
    opcionM = 0
    while opcionM != 21:
        menu()
        opcionM= input("Que accion quieres realizar: ")
        match opcionM:
            case '1': 
                crearRegistro()
            case '2': 
                crearRegistros()
            case '3':
                actReg()
            case '4':
                actRegs()
            case '5': 
                obtFilt()
            case '6': 
                obtFilts()
            case '7': 
                obtNoNull()
            case '8': 
                obtNoAttr()
            case '9': 
                obtCoincList()
            case '10': 
                obtNumMay()
            case '11': 
                obtCondOR()
            case '12': 
                obtNoCond()
            case '13': 
                delReg()
            case '14': 
                delRegs()
            case '15': 
                selAsc()
            case '16': 
                selDesc()
            case '17': 
                selLim10()
            case '18': 
                selExpr()
            case '19': 
                selArray()
            case '20': 
                selEvaNoRegex()
            case '21': 
                break
            case _: 
                print(f"Opcion invalida, por favor intente de nuevo")

    mongo.close()


if __name__ == "__main__":
    main()