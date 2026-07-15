videojuegos = {
    "001": ["The Legend of Zelda", "Aventura", "2023"],
    "002": ["FIFA 24", "Deportes", "2023"],
    "003": ["Minecraft", "Sandbox", "2011"],
    "004": ["Call of Duty", "Accion", "2022"],
    "005": ["Stardew Valley", "Simulacion", "2016"],
    "006": ["Mario Kart", "Carreras", "2023"],
    "007": ["Elden Ring", "Aventura", "2022"],
    "008": ["Among Us", "Fiesta", "2018"],
    "009": ["Valorant", "Accion", "2020"],
    "010": ["Animal Crossing", "Simulacion", "2020"],
    "011": ["God of War", "Aventura", "2022"],
    "012": ["Fortnite", "Accion", "2017"],
}

def menu():
    print ("*** MENU PRINCIPAL ***")
    print ("1.- Juegos por género.")
    print ("2.- Juegos por año.")
    print ("3.- Eliminar juego.")
    print ("4.- Salir")

def validar_opcion():
    while True:
        try:
            opc = int(input("ingrese una opción: "))
            if opc >=1 and opc <=4:
                return opc
            else:
                print ("error, solo puedes elegir del 1 al 4")
        except:
            print ("error, debes escribir solo numeros")

def validar_año(año):
    try:
        anios = int(año)
        if anios >2000 and anios <2026:
            return True
        return False
    except:
        return False

def juegos_por_genero(videojuegos, generos):
    lista_nombres = []
    for v in videojuegos.values():
        if v[1] == generos:
            lista_nombres.append(v[0])
    if len(lista_nombres) == 0:
        print("no hay juegos de este genero")
    else:
        print(lista_nombres)

def juegos_por_año(videojuegos, años):
    contador = 0
    for x in videojuegos.values():
        if x[2] == años:
            contador += 1
    total = len(videojuegos)
    porcentaje = round((contador / total) * 100, 1)
    return porcentaje

def eliminar_videojuego(juego, videojuegos):
    for k, v in videojuegos.items():
        if v[0].lower() == juego.lower():
            videojuegos.pop(k)
            print("videojuego eliminado con exito")
            return
    print("no existe el videojuego que buscas")

while True:
    menu()
    opc = validar_opcion()
    if opc == 1:
        buscar_genero = input("ingrese el genero del videojuego: ").title()
        juegos_por_genero(videojuegos, buscar_genero)
    elif opc == 2:
        while True:
            buscar_año = input("ingrese el año: ")
            if validar_año(buscar_año):
                resultado = juegos_por_año(videojuegos, buscar_año)
                print (f"el porcentaje es {resultado}")
                break
            else:
                print ("ingrese un año valido")
    elif opc == 3:
        eliminar_juego = input("ingrese nombre del juego que desea eliminar: ")
        eliminar_videojuego(eliminar_juego,videojuegos)
    elif opc == 4:
        break