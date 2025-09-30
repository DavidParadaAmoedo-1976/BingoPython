carton_bingo = []
contador = 0    
numero_carton = 0
contador_numeros = 0
numeros_salidos = [23, 89, 8, 77, 1, 12, 16, 37, 27, 2, 3, 56, 4, 5, 56, 6, 7, 8, 9, 10, 11, 13, 14, 15] # introduce una lista de numeros para comprobar que funciona, en el programa bingo 
print([numeros_salidos])    
print("Vamos a comprobar la linea  ")
print("introduce los 15 números del BINGO de 1 en 1, para comprobar")


while len(carton_bingo) != 15:                                      # comprueba que la longitud de numeros del carton sea correcta y pide números hasta que lo sea
    numero_carton = int(input(f"numero {contador_numeros+1} de 15: "))# pide un número del carton indicando cual es
    while numero_carton < 1 or numero_carton > 99:                  # comprueba que el número esté dentro del rango correcto
        print("numero incorrecto, introduce un número correcto ")   # muestra este mensaje si no está dentro del rango
        numero_carton = int(input(f"numero {contador_numeros+1} de 15: "))# y vuelve a pedir el número
    carton_bingo.append(numero_carton)                              # añade el número a una lista del carton
    contador_numeros += 1                                           # sube 1 al contador, para que solo guarde 5 números

for j in range(15):                                                  
    if carton_bingo[j] in numeros_salidos[:]:                       # comprueba que los números del carton que canto la linea este dentro de los del sorteo
        contador += 1                                               # suma 1 a un contador cuando el número está en la lista

if contador == 15:                                                  # si los quince números son correctos
    print("Has ganado el bingo")
    print("sale del bingo")                            
else:
    print("se ha cantado un bingo erroneo, seguimos con el juego")
    print("sigue jugando")



