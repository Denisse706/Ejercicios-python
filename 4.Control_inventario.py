#Control de inventario de una tienda
#CREA UN PROGRAMA QUE PERMITA AGREGAR O QUITAR PRODUCTOS DE UN INVENTARIO 
#EL USUARIO DEBE PODER ELEGIR ENTRE
#-AGREGAR UN PRODUCTO CON SU CANTIDAD *
#-QUITAR CIERTA CANTIDAD DE UN PRODUCTO EXISTENTE
#-VER EL INVENTARIO COMPLETO
#EL PROGRAMA FINALIZA CUANDO EL USUARIO SELECCIONES SALIR *

inventario = {}

while True:
    print("\n OPCIONES:")
    print("1. AGREGAR PRODUCTO")
    print("2. QUITAR PRODUCTO")
    print("3. VER INVENTARIO")
    print("4. SALIR")
    try:
        opcion = int(input("\nELIJE UNA OPCIÓN (NÚMERO): "))
    except ValueError:
        print("\nEntrada inválida. Por favor, escribe un número.")
    if opcion == 4:
        break
    elif opcion == 1:
        producto = input("\nIngresa el nombre del producto a añadir: ")
        cantidad = int(input("\nIngrese la cantidad: "))
        if producto in inventario:
            inventario[producto] += cantidad
            print(f"\nCantidad añadida: {cantidad} \nNombre del producto: {producto} \nAhora hay {cantidad} unidades")
        else:
            inventario[producto] = cantidad
            print(f"\nSe acreado el producto: {producto} \nUnidades añadidas: {cantidad}")
    
    elif opcion == 2:
        producto = input("\nIngrese el nombre del producto a quitar: ")
        cantidad = int(input("\nIngresa la cantidadd a quitar: "))
        
        #1- Comprobar si el producto existe.
        if producto not in inventario:
            print("\n¡Error! el producto no se encuentra")
            continue
    else:
        #2- Comprobar si hay suficiente cantidad.
        if cantidad > inventario[producto]:
            print("\n¡Error! producto con cantidad insuficiente")

        #4- Si la cantidad es igual, eliminar.
        elif cantidad == inventario[producto]:
            del inventario[producto]
            print(f"\nSe han quitado las unidades de {producto} del inventario")
        
        #3- Si hay suficiente cantidad pero no es igual, restar.
        else:
            inventario[producto] -= cantidad
        print(f"\nSe ha quitado {cantidad} {producto}")

    if opcion == 3:
        print("\nInventario actual:")
        if not inventario:
            print("\nInventario vacio")
        else:
            for producto, cantidad in inventario.items():
                print(f"{producto}: {cantidad}")
    


