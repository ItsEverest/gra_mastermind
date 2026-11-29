from silnik import generuj

wybor = [0, 0, 0, 0]
wynik = ["X", "X", "X", "X"]
proba = 0

def guess():
    for i in range(len(wybor)):
        temp = int(input(f"Podaj liczbę {i + 1}: "))
        wybor[i] = temp

def ocen(tablica):
    
    # reset wyniku
    for i in range(len(wynik)):
        wynik[i] = "X"
    
    kopia_tablicy = tablica.copy()

    # bezposrednie trafienie
    for i in range(len(tablica)):
        if wybor[i] == kopia_tablicy[i]:
            wynik[i] = wybor[i]
            kopia_tablicy[i] = None  

    # trafienie ze zla pozycja
    for i in range(len(tablica)):
        if wynik[i] == "X" and wybor[i] in kopia_tablicy:
            wynik[i] = "?"
            indeks = kopia_tablicy.index(wybor[i])
            kopia_tablicy[indeks] = None  


        
#print("Tablica: ", tablica)
tablica = generuj() 
while True:
    guess()
    proba = proba + 1
    ocen(tablica)
    print("Twój wybór:", wybor)
    print(wynik)
    if "X" not in wynik:
        print("Gratulacje! Liczba prób:", proba)
        break               

