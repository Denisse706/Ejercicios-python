#CREA UN PROGRAMA QUE PERMITA INGRESAR AL USUARIO LAS CALIFICACIONES DE VARIOS ESTUDIANTES
#INGRESANDO: NOMBRE DEL ESTUDIANTE, MATERIA, CALIFICACION
#CUANDO EL USUARIO ESCRIBA "fin" TERMINARA DE INGRESAR ALUMNOS
#INGRESANDO -1 PARA TERMINAR DE INGRESAR CALIFICACIONES DE ESE ALUMNO
#SE DEBE CALCULAR, PROMEDIO DEL ESTUDIANTE Y MOSTRAR PROMEDIO DEL GRUPO DE ESTUDIANTES SEGUN LA ASIGNATURA
estudiantes = {}
materias_grupo = {}

while True:
    nombre = input("Ingrese el nombre del estudiante (o 'fin' para terminar): ")
    if nombre.lower() == "fin":
        break

    estudiantes[nombre] = {}
    
    while True:
        materia = input(f"Ingrese la materia para {nombre} (o 'fin' para terminar materias): ")
        if materia.lower() == "fin":
            break
        
        calificaciones = []
        while True:
            calificacion = input(f"Ingrese calificación para {materia} (o '-1' para terminar): ")
            if calificacion == "-1":
                break
            try:
                nota = float(calificacion)
                calificaciones.append(nota)
                
                # Agregar a promedio por materia en el grupo
                if materia not in materias_grupo:
                    materias_grupo[materia] = []
                materias_grupo[materia].append(nota)

            except ValueError:
                print("Ingresa una calificación válida.")
        
        if calificaciones:
            estudiantes[nombre][materia] = calificaciones

print("\n--- Promedios por estudiante ---")
for estudiante, materias in estudiantes.items():
    suma_total = 0
    cantidad = 0
    for califs in materias.values():
        suma_total += sum(califs)
        cantidad += len(califs)
    promedio = suma_total / cantidad if cantidad > 0 else 0
    print(f"{estudiante}: promedio general = {promedio:.2f}")

print("\n--- Promedios por materia (grupo) ---")
for materia, califs in materias_grupo.items():
    promedio = sum(califs) / len(califs)
    print(f"{materia}: promedio del grupo = {promedio:.2f}")

