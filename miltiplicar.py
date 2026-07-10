#Este programa imprime tablas de multiplicar del rango 1 al 10 
#También esta tabla de multiplicar es muy corta acoparación de lo usual ya que no se escribio
#una por una y se escribio algo mas corto.
for i in range(1,11):
#En la linea 4, se empezo por un ciclo con el for se puso una variaable de el numero que 
# dicta las tablas in range es lo que va dictar los rangos de los números que van a
# abarcar y (1,11) son los numero pero se puso 11 ya que toma encuenta solo hasta un 
# número antes es decir si se hubiera puesto 10 solo la tabla contaria hasta el 9
# Dict el numero de la tabla por la cul se multiplicara.  
    print("Tabla de multiplicar del", i )
#En la linea 9 se imprimira el texto establecido pera la i es la variable que cambiará
#con forme el número de la tabla.
    for j in range(1,11):
#En la linea 12 se volvió a usar el ciclo for pero esto para los numeros 
# que se  multiplicarán es lo mismo que el de arriba pero es para el segundo número
#Ese número se representara por otra variable que es la j. 
        print(i, "*", j, "=", i*j)
#En la linea 17 se imprimira la acción y la forma de como se vera la multiplicación
#Se establecio que el asterisco es de la multiplicación y el signo igual que se vea en todas.
#i*j esto es la acción para que se haga la multiplicación.
    print("\n")
#En la linea 21 y última solo se imprime los espacios entre cada renglón.
 