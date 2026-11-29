from silnik import generuj

wybor = [0, 0, 0, 0]
wynik = ["X", "X", "X", "X"]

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

def gra(aktualizuj, limit=5):
    tablica = generuj() 
    proba = 0
    historia = []

    while proba < limit:
        guess()
        proba = proba + 1

        ocen(tablica)

        historia.append((wybor.copy(), wynik.copy()))
        aktualizuj(wybor.copy(), wynik.copy(), historia.copy(), proba)

        if "X" not in wynik and "?" not in wynik:
            return True, proba, tablica

    return False, proba, tablica

