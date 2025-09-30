 
import random
import os


titulo = """
    ___    ____  ____     ____  _____   ____________     
   /   |  / __ \\ / __ \\   / __ )/  _/ | / / ____/ __ \\    
  / /| | / /_/ / /_/ /  / __  |/ //  |/ / / __/ / / /    
 / ___ |/ ____/ ____/  / /_/ // // /|  / /_/ / /_/ /     
/_/  |_/_/   /_/      /_____/___/_/ |_\\____/\\____/      
"""


                                                    


def tabla_de_numeros(max, lista_tachar):

    #crear matrix con 9 filas y 10 columnas

 

    columnas = 10
    filas = max //columnas
    tabla = []

    for f in range(filas):
        for c in range(columnas):
            tabla.append(c+1+f*10)
        print()

    for valor in lista_tachar:
        tabla[tabla.index(valor)] = "(" + str(valor) + ")"


    for index in range(1,len(tabla)+1):
        if index % 10:
            print (tabla[index-1], end="\t")
        else:
            print (tabla[index-1], end="\n")
        



def numero_aleatorio(entrada):

    return random.randint(1,entrada)


carton=90
lista_numeros_sacados=[]
salir= False

def duplicados(lista_numeros_sacados):
    for n in lista_numeros_sacados:
        if lista_numeros_sacados.count(n) == 2:
            lista_numeros_sacados.remove(n)
            return True
    
    return False

def comprobacion_jugador(lista_numeros_sacados, modo):
    
    #modo linea o bingo

    numeros_jugador=[]
    match modo:
        case "linea":
            print("Indroduzca los numeros de la linea para comprobar\nPara salir escriba \"salir\"")
        case "bingo":
            print("Indroduzca los numeros del bingo para comprobar\nPara salir escriba \"salir\"")
        
    entrada_teclado=""
    while not entrada_teclado=="salir":
        entrada_teclado=input()
        try:
            numeros_jugador.append(int(entrada_teclado))
        except:
            continue

        print(numeros_jugador)
    contador = 0
    for valor in numeros_jugador:

        if lista_numeros_sacados.count(valor)==1:
            contador+=1
      
    
    match modo:
        case "linea":
            if contador == len(numeros_jugador):
                print(f"La linea {sorted(numeros_jugador)} es correcta")
            else:
                print(f"La linea {sorted(numeros_jugador)} NO ES correcta")

        case "bingo":

            if contador == len(numeros_jugador):
                print(f"El bingo {sorted(numeros_jugador)} es correcto")

                return True

            else:
                print(f"El bingo {sorted(numeros_jugador)} NO ES correcto")
    
    

if __name__ == "__main__":

    

        while not salir:
            
            print(titulo)

            print("""
Bienvenidos al generador de numeros de bingo, 
                  
    Para iniciar pulsa ESPACIO 
                  
    Pulsa 1 para comprobar Linea
                  
    Pulsa 2 para comprobar Bingo
                  
    Para salir pulsa 0""")
            opcion=input()
            os.system("cls")
   
            match opcion:

                case "0": 
                    salir=True
                    
                case "1": #comprobar linea
                    comprobacion_jugador(lista_numeros_sacados, "linea")

                    tabla_de_numeros(carton, lista_numeros_sacados)

                case "2": #comprobar bingo
                    if comprobacion_jugador(lista_numeros_sacados, "bingo"):
                        print("Felicidades, hay un ganador!!!")
                        exit(0)
                    else:
                         print("Seguimos jugando, Bingo no valido")   
                                   
                    tabla_de_numeros(carton, lista_numeros_sacados)
 

                case " ":
                                    
                    lista_numeros_sacados.insert(0,numero_aleatorio(carton)) 

                    while duplicados(lista_numeros_sacados) and not len(lista_numeros_sacados)==90:
                        lista_numeros_sacados.insert(0,numero_aleatorio(carton)) 
                        continue 
                    else:    
                        
                        tabla_de_numeros(carton, lista_numeros_sacados)


  