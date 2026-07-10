alumnos = int(input("\nIngresa el número de alumnos: ")) 
acumulador = 0
for i in range (alumnos):
    calificación = float(input("ingresa la calificación del alumno{}: ".format(i+1)))
    calificación = -1
    while calificación < 0 or calificación >= 101:
        print("\ncalificación no valida (0-100).")
        calificación = float(input("ingresa la calificación del alumno{}: ".format(i+1)))
        acumulador += calificación 
        promedio = acumulador / alumnos
print("El promedio del grupo es: " , promedio)
if promedio >= 70:
    print("APRODADOS")
else:
    print("grupo reprebado")
          

