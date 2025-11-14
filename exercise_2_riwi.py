# ------------------- INVENTARIO ---------------------------
inventario = []


# --------------------- MENU---------------------------------
def menu():
    print(''' 
    --------------------------------------------
                    MENU
    --------------------------------------------
          
          1. AGREGAR PRODUCTO
          2. MOSTRAR INVENTARIO
          3. CALCULAR ESTADISTICAS
          4. SALIR
''')
    try: 
        option = int(input("Elije el numero de una opción: \n"))
    except: 
        print()
        print("por favor elige una opcion correcta\n")
        return menu()
        
    return option

# -------------------- AGREGAR PRODUCTO --------------------
def agregar_producto():
    nombre=input("dame el nombre del producto: ")

    try:
        precio = float(input("dame el precio del producto: "))
    except:  
        print()
        print("Ingrese un precio correcto mayor a 00.00")

    try:
        cantidad=int(input("dame la cantidad de producto: "))
    except:
        print()
        print("Ingrese su cantidad correcta mayor a 00.00")

    producto = {
        "nombre": nombre,
        "precio": precio,
        "cantidad": cantidad
    }
    inventario.append(producto)
    print('''
            ------------------------------------------------------
                        PRODUCTO AGREGADO CON EXITO
            ------------------------------------------------------
        ''')

# -------------------- MOSTRAR PRODUCTO --------------------
def mostrar():
    for i in inventario:
        print(f"nombre: {i['nombre']} | precio: {i['precio']} | cant: {i['cantidad']}")
        print()

# -------------------- CALCULAR ESTADISTICAS --------------------
def calcular_estadisticas():
    valor =0.0
    productos_registrados = 0

    print("ESTADISTICAS")
    for i in inventario:
        print(f"nombre: {i['nombre']} | precio: {i['precio']} | cant: {i['cantidad']}")
        print("-"*50)
        print()
        productos_registrados += 1
        valor += i['precio'] * i['cantidad']
    print(f"valor total del inventario: {valor}")
    print(f"cantidad total de producto registrado, forma 1: {productos_registrados}")
    print(f"cantidad total de producto registrado, forma 2: {len(inventario)}")


def main():
    salida = True
    while salida:

        eleccion = menu()

        if eleccion==1:
            agregar_producto()
        elif eleccion==2:
            mostrar()
        elif eleccion==3:
            calcular_estadisticas()

        elif eleccion==4:
            salida = False
            print("hasta luego")
        
        else:
            print("por favor elige una opcion correcta \n")

main()
# for i in :
#     print(f" cliente {i[0]} \n valor {i[1]}")






    