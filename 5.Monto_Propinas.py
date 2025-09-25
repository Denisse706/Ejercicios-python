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

propina = 0
monto_cuenta = int(input("Ingrese el monto a pagar: "))
print("\n CALIFIQUE LA ATENCION:")
print("1. EXCELENTE")
print("2. BUENO")
print("3. REGULAR")
opcion = int(input("\nELIJE UNA OPCIÓN (NÚMERO): "))

if opcion == 1:
    propina = monto_cuenta / 100 * 20
    monto_total = propina + monto_cuenta 
    print(f"El monto a pagar es de: {monto_total:.2f}")

elif opcion == 2:
    propina = monto_cuenta / 100 * 15
    monto_total = propina + monto_cuenta 
    print(f"El monto a pagar es de: {monto_total:.2f}")

elif opcion == 3:
    propina = monto_cuenta / 100 * 10
    monto_total = propina + monto_cuenta 
    print(f"El monto a pagar es de: {monto_total:.2f}")
