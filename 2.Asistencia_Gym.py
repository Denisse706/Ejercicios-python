#EL PROGRAMA DEBE REGISTRAR LOS NOMBRES DE TODOS LOS QUE INGRESEN AL GIMNASIO
#DEBE DAR EL TOTAL DE PERSONAS REGISTRADAS Y DETENERSE CUANDO SE ESCRIBA FIN


lista_asistencia = [] #esto es para definir que la varible es una lista
#como se trata de un bucle que se detiene con la palabra "fin" usaremos while
while True:
    nombre = input("Ingrese nombre: ")
    if nombre.lower() == "fin":
        break #si el nombre escrito es fin en lower se detiene el programa
    else:
        lista_asistencia.append(nombre) #si no se detiene el programa significa que siguen añadiendose 
        #nombres y estos seras sumados en la variable lista_asistencia



print(f"Total de asistentes: {len(lista_asistencia)}") #len contará los nombres que añadió append a la variable
print(lista_asistencia)