#EN EL CINE LA VENTA DE ENTRADAS DEPENDE DE LA EDAD
#MPERSONAS > 12 AÑOS PAGAN 5$
#PERSONAS >= 12 A 65 AÑOS PAGAN 10$
#PERSONAS < 65 AÑOS PAGAN 7$

personas_menores = 5
personas_grandes = 10
personas_mayores = 7
monto_a_pagar = 0

cantidad_de_entradas = int (input("Ingrese la cantidad de entradas que desea comprar: "))

for entrada in range(cantidad_de_entradas):
    edad = int(input("Ingrese la edad: "))
    if edad < 12:
        valor = personas_menores
        monto_a_pagar += valor
    elif edad >= 12 and edad <= 65:
        valor = personas_grandes
        monto_a_pagar += valor
    elif edad > 65:
        valor = personas_mayores
        monto_a_pagar += valor
    

print (f"El monto a pagar de las entradas es de {monto_a_pagar}$")