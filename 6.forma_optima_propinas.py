#CALCULA PROPINAS
#EL USUARIO DEBE INGRESAR EL MONTO DE LA CUENTA A PAGAR
#CALIFICAR AL MESERO:
#1. EXCELENTE = 20%
#2. BUENO = 15%
#3. REGULAR = 10%
#MUESTRA EL MONTO TOTAL CON LA PROPINA INCLUIDA

#monto de la cuenta
#propina = monto de la cuenta / 100 * 20
#propina = monto de la cuenta / 100 * 15
#propina = monto de la cuenta / 100 * 10
#monto total = #propina + monto de la cuenta

porcentajes = {1: 20, 2: 15, 3: 10} #creamo un diccionario para guardar en un solo lugar los porccentajes

try: #encerramos todo en un try
    monto_cuenta = float(input("Ingrese el monto a pagar: "))
    print("\nCALIFIQUE LA ATENCIÓN:")
    print("1. EXCELENTE")
    print("2. BUENO")
    print("3. REGULAR")
    opcion = int(input("ELIJE UNA OPCIÓN (NÚMERO): "))
    
    if opcion in porcentajes:
        propina = monto_cuenta * porcentajes[opcion] / 100 #la propina = monto de la cuenta 
        #por los porcentajes que se encuentran en el diccionario y que segun el numero de la variable [opcion] va a dividir entre 100
        monto_total = monto_cuenta + propina #el monto total es la suma de el monto de la cuenta mas la propina
        print(f"\nPropina: {propina:.2f}")
        print(f"Total a pagar: {monto_total:.2f}")
    else:
        print("Opción inválida.")
except ValueError: #al encerrar todo en try podemos tener un codigo sin errores en el caso de que se escriba dato
    #que no sea un numero de las opciones
    print("Entrada inválida. Por favor, escribe solo números.")