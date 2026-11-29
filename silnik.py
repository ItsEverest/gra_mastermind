import random

tablica = [0, 0, 0, 0]

def generuj(): # generowanie tablicy
    
    
    for i in range(len(tablica)):
        tablica[i] = random.randint(0, 9)
    
    return tablica


generuj()

