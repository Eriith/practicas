PRECIO = 80
edad = int(input("¿CUANTOS AÑOS TIENES?: "))
if edad < 12 or edad > 60:
    print("EL PRECIO DE TU BOLETO ES : " , PRECIO / 2)
else:
    print("EL PRECIO DE TU BOLETO ES: $ " , PRECIO)