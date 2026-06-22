pin_correcto = 4321

intentos = 0
intentos_max = 3

while intentos < intentos_max : 
    entrada = input("ingrese un numero de 4 cifra:") 
    salida = int (entrada)


    if salida == pin_correcto:
       print("pin correcto")
       break
    else:
        print("pin incorrecto")
        intentos+=1
if intentos_max == intentos :
    print("¡LLAGASTE A LA MAX DE INTENTOS!")

    



