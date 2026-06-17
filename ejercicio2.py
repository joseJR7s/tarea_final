def mostrar_menu():
    print("""===MENÚ PRINCIPAL===
    1. Registrar reserva
    2. Buscar reserva
    3. Eliminar reserva
    4. Actualizar confirmaciones
    5. Mostrar reservas
    6. Mostrar reservas confirmadas
    7. Salir""")

def leer_opcion(): 
    while True:
        try: 
            opcion = int(input("Selecione una opción: "))
            if opcion >=1 and opcion<=7:
                return opcion 
            print("Error: debe ingresar una opción entre 1 y 7")
        except ValueError:
            print("Error: debe ingresar un número")

def validar_codigo_reserva(valor):
    if  len (valor) == 7  and valor.upper()[0]=="R" and " " not in valor:
        return True
    return False

def validar_nombre_solicitante(valor):
     if len(valor) >= 5 and valor.replace(" ", "").isalpha():
         return True
     return False

def validar_tipo_sala(valor):
    if valor.upper()=="P" or valor.upper()=="M" or valor.upper()=="G":
        return True
    return False

def validar_cantidad_personas(valor):
    try:
        personas = int(valor)
        if personas >=2 and personas <= 20:
            return True
        return False
    except ValueError:
        return False
    
def validar_horas_reserva(valor):
    try:
        horas = int(valor)
        if horas >=1 and horas <= 8:
            return True
        return False
    except ValueError:
        return False
    
    
def buscar_reserva(reservas, codigo_reserva):
    for posicion in range (len(reservas)):
        if reservas [posicion] ["codigo_reserva"] == codigo_reserva:
            return posicion
    return -1
    
def agregar_reserva(reservas):
    while True:
        codigo = input("Ingrese código de reserva (Ej: R123456): ")
        if not validar_codigo_reserva(codigo):
            print("Error: El código debe empezar con 'R', tener exactamente 7 caracteres y no contener espacios")
            continue
        if buscar_reserva(reservas, codigo) != -1:
            print("Error: Este código de reserva ya está registrado. Ingrese uno diferente")
            continue
        break

    while True:
        name_visit = input("Ingrese el nombre del visitante: ")
        if validar_nombre_solicitante(name_visit):
            break
        print("Error! nombre inválido")

   
    while True:
        sala = input("Ingrese el tipo de sala (P, M, G ): ")
        if validar_tipo_sala(sala):
            sala = sala.upper()
            break
        print("Error! sala inválida")

    while True:
        cantidad_people = input("Ingrese la cantidad de personas que desea agregar: ")
        if validar_cantidad_personas(cantidad_people):
            cantidad_people = int(cantidad_people)
            break
        print("Error! cantidad inválida")

    while True:
        horas = input(" Ingrese la cantidad de horas: ")
        if validar_horas_reserva(horas):
            horas = int(horas)
            break
        print("Error! cantidad inválida")
    

    nueva_reserva = {
        "codigo_reserva": codigo,
        "nombre_solicitante": name_visit,
        "tipo_sala": sala,
        "cantidad_personas": cantidad_people,
        "horas_reserva": horas,
        "confirmada": False 
    }
        
    reservas.append(nueva_reserva)
    print("\n¡Reserva registrada con éxito!")
   

def eliminar_reserva(reservas, codigo_reserva):
    posicion = buscar_reserva(reservas, codigo_reserva)
    if posicion == -1:
        return False
    else:
        reservas.pop(posicion)
        return True
    
def actualizar_confirmaciones(reservas):
    for reserva in reservas:
            if reserva ["cantidad_personas"] >= 10:
                reserva["confirmada"] = True
            else:
                reserva["confirmada"] = False  

def mostrar_reservas(reservas):
    if len (reservas) != 0:
           print("============LISTADO DE RESERVAS=====================")
           for reserva in reservas:
            print(f"Código de Reserva:  {reserva['codigo_reserva']}")
            print(f"Solicitante:        {reserva['nombre_solicitante']}")
            print(f"Tipo de Sala:       {reserva['tipo_sala']}")
            print(f"Cantidad de Personas:     {reserva['cantidad_personas']}")
            print(f"Horas de Reserva:   {reserva['horas_reserva']}")
            print(f"¿Confirmada?:       {reserva['confirmada']}")
    else:
       print("No existen reservas registradas en el sistema")

def mostrar_reservas_confirmadas(reservas):
    if len(reservas) != 0:
        print("================RESERVAS CONFIRMADA ================")
        encontradas = False  
        for reserva in reservas:
            if reserva["confirmada"] == True: 
                print(f"Código de Reserva:     {reserva['codigo_reserva']}")
                print(f"Solicitante:           {reserva['nombre_solicitante']}")
                print(f"Tipo de Sala:          {reserva['tipo_sala']}")
                print(f"Cantidad de Personas:  {reserva['cantidad_personas']}")
                print(f"Horas de Reserva:      {reserva['horas_reserva']}")
                print(f"¿Confirmada?:          {reserva['confirmada']}")
                print("-----------------------------------------------------------")
                encontradas = True  
        if not encontradas:
            print("No hay ninguna reserva confirmada actualmente")
    else:
        print("No existen reservas registradas en el sistema.")


lista_reservas = []

while True:
    mostrar_menu() 
    opcion = leer_opcion()

    if opcion == 1:
        print("---REGISTRAR NUEVA RESERVA---")
        agregar_reserva(lista_reservas)
    
    elif opcion == 2:
        print("\n--- BUSCAR RESERVA ---")
        code = input("Ingrese el código de reserva a buscar: ")
        posicion = buscar_reserva(lista_reservas, code)
        if posicion != -1:
            print(f"¡Reserva encontrada! Se encuentra en la posición (índice) {posicion} de la lista")
        else:
            print("Error: La reserva no fue encontrada en el sistema")

    elif opcion == 3:
        print("\n---ELIMINAR RESERVA---")
        code = input("Ingrese el código de la reserva que desea eliminar: ")
        if eliminar_reserva(lista_reservas, code):
            print("Solicitud eliminada correctamente")
        else:
            print("Error: Solicitud no encontrada")
    
    elif opcion == 4:
        print("\n---ACTUALIZACION DE CONFIRMACIONES---")
        actualizar_confirmaciones(lista_reservas)
        print("Estados de confirmación actualizados")
    
    elif opcion == 5:
        mostrar_reservas(lista_reservas)

    elif opcion == 6:
        mostrar_reservas_confirmadas(lista_reservas)

    elif opcion == 7:
        print("Gracias por utilizar el sistema, ADIOSS")
        break