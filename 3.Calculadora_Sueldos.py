#EL PROGRAMA DEBE REGISTRAR LAS HORAS TRABAJADAS Y EL SUELDO DE CADA EMPLEADO
#SI UN EMPLEADO TRABAJA MAS DE 40H LAS EXTRAS SE PAGAN A 50% ADICIONAL DEL VALOR DE SU HORA
#CUANDO ALGUN USUARIO O EMPLEADO ESCRIBA 0 EL PROGRAMA DEBE DETENERSE
#AL FINAL DEBE MOSTRAR EN PANTALLA EL SUELDO DE CADA EMPLEADO

sueldos = []

while True:
    nombre = input("Ingrese nombre del empleado (0 para finalizar): ")
    if nombre == "0":
        break
    h_t = int(input("Ingrese las horas trabajadas: "))

    v_h = float(input("Ingrese el valor de su hora de trabajo: "))

    #calculamos sueldo base
    sueldo_base = 40 * v_h
    #calculamos el sueldo total del empleado
    sueldo_total = h_t * v_h
    sueldo_extra = 0 

    #si las horas son mayores a 40
    if h_t > 40:
        #calcular horas extras, las 40 horas trabajadas mas el excedente
        horas_extras = h_t - 40
        
        #sacamos el 50% del valor de la hora del empleado
        valor_extra = v_h / 100 * 50
        
        #calculamos el valor total de las horas extras
        sueldo_extra = valor_extra * horas_extras
        
        #calculamos el sueldo final
        sueldo_final = sueldo_total + sueldo_extra

    #Agregamos los datos con append a la lista sueldos
    sueldos.append({
        "Nombre": nombre,
        "Horas trabajadas": h_t,
        "Sueldo Base": sueldo_base,
        "Sueldo Extra": sueldo_extra,
        "sueldo Total": sueldo_final
    })

    print(sueldos)



#horas trabajadas
#sueldo por hora
#sueldo total = horas trabajadas * sueldo por hora
#excedente de horas =  horas trabajadas - 40 
#valor de las horas extras = sueldo por hora / 100 por 50
#sueldo de sus horas extras = excedente de horas * valor de horas extras
#sueldo final = sueldo de sus horas extras + el sueldo total

#h_t = 45
#s_h = 100
#sueldo_t = 4500
#ex_hs = h_t - 40  (=40)
#v_h_ex = s_h / 100 * 50 (=50)
#sueldo_extra_total = ex_hs * v_h_ex (5 * 50 = 250) 
#sueldo final = sueldo_t + sueldo_extra_totla = 4750