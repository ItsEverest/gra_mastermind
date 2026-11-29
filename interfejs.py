from kolory import bcolors
import os

from ocena import gra


def aktualizuj(wybor, wynik, historia, proba):
    wyczysc()

    print(bcolors.WARNING + "* * * *\n" + bcolors.ENDC)
    print(bcolors.OKBLUE + f"Komputer wylosowal 4 cyfrowy kod. Proba {proba}/5" + bcolors.ENDC)

    for stare_wybor, stare_wynik in historia:
        print("Twoj wybor:", stare_wybor)

        for znak in stare_wynik:
            if znak == "X":
                print(bcolors.GRAY + "X " + bcolors.ENDC, end="")
            elif znak == "?":
                print(bcolors.YELLOW + "? " + bcolors.ENDC, end="")
            else:
                print(bcolors.OKGREEN + str(znak) + " " + bcolors.ENDC, end="")
        print("\n")




def main():

    # Petla menu
    while True:
        wyczysc()
        print(bcolors.HEADER + "Witaj w grze Mastermind\n" + bcolors.ENDC)
        print(bcolors.WHITE + "(1) Rozpocznij gre\n" + bcolors.ENDC)
        print(bcolors.WHITE + "(2) Zasady\n" + bcolors.ENDC)
        print(bcolors.WHITE + "(3) Wyjdz\n" + bcolors.ENDC)

        match input():
            case "1":
                startgry()
            case "2":
                zasady()
            case "3":
                wyczysc()
                break
            case _:
                continue

# Wyswietlenie zasad

def zasady():
    wyczysc()
    print(bcolors.WHITE + "Komputer wylosuje 4 losowe cyfry\n" \
    "Twoim zadaniem jest odgadnac ten ukryty kod\n" \
    "Cyfry ktore odgadniesz beda zaznaczane roznymi kolorami:\n\n" + bcolors.ENDC + \
    bcolors.OKGREEN + "- zielony - kiedy cyfra i jej polozenie sie zgadza\n" + bcolors.ENDC + \
    bcolors.YELLOW + "- zolty - kiedy cyfra znajduje sie w kodzie ale polozenie jest zle\n" + bcolors.ENDC + \
    bcolors.GRAY + "- szary - jesli cyfry w ogole nie ma w kodzie\n\n" + bcolors.ENDC + \
    bcolors.OKBLUE + "Kliknij aby kontynowac" + bcolors.ENDC)
    input()

# Petla gry

def startgry():
    while True:
        wyczysc()
        print(bcolors.WARNING + "*" + bcolors.ENDC)
        czekaj(1)

        wyczysc()
        print(bcolors.WARNING + "* *" + bcolors.ENDC)
        czekaj(1)

        wyczysc()
        print(bcolors.WARNING + "* * *" + bcolors.ENDC)
        czekaj(1)

        wyczysc()
        print(bcolors.WARNING + "* * * *" + bcolors.ENDC)
        

        wygrana, proba, tablica = gra(aktualizuj, 5)

        wyczysc()

        if wygrana:
            print(bcolors.OKGREEN + f"Gratulacje! Liczba prob: {proba}" + bcolors.ENDC)
        else:
            print(bcolors.FAIL + "Nie udalo sie!" + bcolors.ENDC)
            print("Kod to:", tablica)

        print()
        print(bcolors.WHITE + "(1) Sprobuj jeszcze raz\n" + bcolors.ENDC)
        print(bcolors.WHITE + "(2) Menu\n" + bcolors.ENDC)

        while True:
            match input():
                case "1":
                    break
                case "2":
                    return
                case _:
                    continue
    

# funkcja do czyszczenia terminala
def wyczysc():
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")

# funkcja do pauzy w programie
def czekaj(sek):
    if os.name == "nt":
        os.system(f"timeout /t {sek} /nobreak > nul")
    else:
        os.system(f"sleep {sek}")

main()

