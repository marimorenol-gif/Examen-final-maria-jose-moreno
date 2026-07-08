def validar_codigo(codigo, juegos):
    if codigo.strip() == "":
        return False
    return True

def validar_titulo(titulo):
    return titulo.strip() != ""

def validar_plataforma(plataforma):
    return plataforma.strip() != ""

def validar_genero(genero):
    return genero.strip() != ""

def validar_clasificacion(clasificacion):
    return clasificacion.upper() in ['E', 'T', 'M']

def validar_multiplayer(multiplayer):
    return multiplayer.lower() in ['s', 'n']

def validar_editor(editor):
    return editor.strip() != ""

def validar_precio(precio):
    return precio > 0

def validar_stock(stock):
    return stock >= 0

def buscar_codigo(codigo, inventario):
    return codigo.upper() in inventario

def stock_plataforma(plataforma, juegos, inventario):
    total_stock = 0
    for cod, datos in juegos.items():
        if datos[1].lower() == plataforma.lower():
            if cod in inventario:
                total_stock += inventario[cod][1]
    print(f"El total de stock disponibles es: {total_stock}")

def busqueda_precio(p_min, p_max, juegos, inventario):
    resultados = []
    for cod, datos_inv in inventario.items():
        precio = datos_inv[0]
        stock = datos_inv[1]
        if p_min <= precio <= p_max and stock > 0:
            if cod in juegos:
                titulo = juegos[cod][0]
                resultados.append(f"{titulo}--{cod}")
    
    if len(resultados) == 0:
        print("No hay juegos en ese rango de precios.")
    else:
        resultados.sort() 
        print(f"Los juegos encontrados son: {resultados}")

def actualizar_precio(codigo, nuevo_precio, inventario):
    if buscar_codigo(codigo, inventario):
        inventario[codigo.upper()][0] = nuevo_precio
        return True
    return False

def agregar_juego(codigo, titulo, platform, genre, classification, mp_input, ed, price, stk, dc_juegos, dc_inventario):
    cod_upper = codigo.upper()
    if cod_upper in dc_juegos:
        return False
    mp_bool = True if mp_input.lower() == 's' else False
    dc_juegos[cod_upper] = [titulo, platform, genre, classification.upper(), mp_bool, ed]
    dc_inventario[cod_upper] = [price, stk]
    return True

def eliminar_juego(codigo, juegos, inventario):
    if buscar_codigo(codigo, inventario):
        cod_upper = codigo.upper()
        juegos.pop(cod_upper)
        inventario.pop(cod_upper)
        return True
    return False

def mostrar_menu():
    print("\n== MENÚ PRINCIPAL ==")
    print("1. Stock por plataforma")
    print("2. Búsqueda de juegos por rango de precio")
    print("3. Actualizar precio de juego")
    print("4. Agregar juego")
    print("5. Eliminar juego")
    print("6. Salir")

def leer_opcion():
    while True:
        try:
            opcion_str = input("Ingrese opción: ")
            opcion = int(opcion_str)
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")

juegos = {
    'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],
    'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],
    'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
    'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
    'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False, 'GreenSeed'],
    'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate']
}

inventario = {
    'G001': [9990, 7],
    'G002': [19990, 0],
    'G003': [42990, 3],
    'G004': [14990, 5],
    'G005': [17990, 9],
    'G006': [39990, 2]
}

while True:
    mostrar_menu()
    opcion_elegida = leer_opcion()
    
    if opcion_elegida == 1:
        plataforma = input("Ingrese plataforma a consultar: ").strip()
        stock_plataforma(plataforma, juegos, inventario)
        
    elif opcion_elegida == 2:
        while True:
            try:
                p_min_in = input("Ingrese precio minimo: ")
                p_min = int(p_min_in)
                p_max_in = input("Ingrese precio máximo: ")
                p_max = int(p_max_in)
                
                if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                    busqueda_precio(p_min, p_max, juegos, inventario)
                    break
                else:
                    print("Debe ingresar valores enteros")
            except ValueError:
                print("Debe ingresar valores enteros")
            
    elif opcion_elegida == 3:
        while True:
            codigo = input("Ingrese código del juego: ").strip()
            try:
                nuevo_precio_in = input("Ingrese nuevo precio: ")
                nuevo_precio = int(nuevo_precio_in)
                
                if nuevo_precio > 0:
                    if actualizar_precio(codigo, nuevo_precio, inventario):
                        print("Precio actualizado")
                    else:
                        print("El código no existe")
                else:
                    print("El nuevo precio debe ser un valor entero positivo")
            except ValueError:
                print("Debe ingresar un valor entero válido")
                
            resp = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
            if resp != 's':
                break
            
    elif opcion_elegida == 4:
        codigo = input("Ingrese código del juego: ").strip()
        if not validar_codigo(codigo, juegos):
            print("El código no puede estar vacío")
            continue
            
        titulo = input("Ingrese título: ").strip()
        if not validar_titulo(titulo):
            print("El título no puede estar vacío")
            continue
            
        plataforma = input("Ingrese plataforma: ").strip()
        if not validar_plataforma(plataforma):
            print("La plataforma no puede estar vacía")
            continue
            
        genero = input("Ingrese género: ").strip()
        if not validar_genero(genero):
            print("El género no puede estar vacío")
            continue
            
        clasificacion = input("Ingrese clasificación: ").strip()
        if not validar_clasificacion(clasificacion):
            print("La clasificación debe ser exactamente 'E', 'T' o 'M'")
            continue
            
        multiplayer = input("¿Es multiplayer? (s/n): ").strip()
        if not validar_multiplayer(multiplayer):
            print("Debe ingresar 's' o 'n'")
            continue
            
        editor = input("Ingrese editor: ").strip()
        if not validar_editor(editor):
            print("El editor no puede estar vacío")
            continue
            
        try:
            precio_in = input("Ingrese precio: ")
            precio = int(precio_in)
            if not validar_precio(precio):
                print("El precio debe ser un número entero mayor que cero")
                continue
        except ValueError:
            print("Debe ingresar un valor entero válido para el precio")
            continue
            
        try:
            stock_in = input("Ingrese stock: ")
            stock = int(stock_in)
            if not validar_stock(stock):
                print("El stock debe ser un número entero mayor o igual a cero")
                continue
        except ValueError:
            print("Debe ingresar un valor entero válido para el stock")
            continue
            
        if buscar_codigo(codigo, inventario):
            print("El código ya existe")
        else:
            if agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock, juegos, inventario):
                print("Juego agregado")
            else:
                print("El código ya existe")
            
    elif opcion_elegida == 5:
        codigo = input("Ingrese el código del juego que desea eliminar: ").strip()
        if eliminar_juego(codigo, juegos, inventario):
            print("Juego eliminado")
        else:
            print("El código no existe")
            
    elif opcion_elegida == 6:
        print("Programa finalizado.")
        break