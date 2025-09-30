import random
#def tecla():
global salidos, entrada, numero
salidos = []
entrada = "n"
numero = ""


def sorteo():
    numero = random.randint(1, 99)
    if numero not in salidos:
        salidos.append(numero)
        print(numero)
    juego()


def linea():
#    del salidos[0]
    print([salidos])    
    print("Vamos a comprobar la linea  ")
    premio = input("introduce 0 si la linea es incorrecta o 1 si es correcta  ")
    while premio != "0" and premio != "1":
        premio =input("opcion incorrecta, introduce 0 si el linea es incorrecta o 1 si es correcta  ")
        continue        
    if premio == "1":
        print("has ganado la linea, continuamos para bingo")
        juego()
    else:
        print("La linea es incorrecta, continuamos para linea")
        juego()



def bingo():
    print([salidos])
    premio = input("introduce 0 si el bingo es incorrecto o 1 si es correcto  ")
    while premio != "0" and premio != "1":
        premio = input("opcion incorrecta, introduce 0 si el bingo es incorrecto o 1 si es correcto  ")
        break
    if premio == "1":
        print("Has ganado el bingo")
        return 0
    else:
        print("se ha cantado un bingo erroneo, seguimos con el juego")
        juego()



def juego():
    entrada = input("pulsa una tecla, l para linea o b para bingo ").lower()    
    match entrada:
        case "l":
            linea()
        case "b":
            bingo()
            return True
        case _:
            sorteo()




if __name__ == "__main__":
    while not juego():
        print("El juego esta finalizado")
        break

    
   
    
    
