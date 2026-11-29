from kolory import bcolors
import os

def main():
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

def startgry():
    prob = 5
    counter = 1

    wyczysc()
    print(bcolors.WARNING + "*" + bcolors.ENDC)
    czekaj(1)
    wyczysc()
    print(bcolors.WARNING + "* *" + bcolors.ENDC)
    czekaj(1)
    wyczysc()
    print(bcolors.WARNING + "* * *" + bcolors.ENDC)
    czekaj(1)

    while(counter <= prob):
        wyczysc()
        print(bcolors.WARNING + "* * * *\n" + bcolors.ENDC)

        for i in range(0, counter-1):
            print("EEEE")

        print(bcolors.OKBLUE + f"Komputer wylosowal 4 cyfrowy kod. Proba {counter}/{prob}" + bcolors.ENDC)

        while True:
            temp = input()

            if(len(temp) != 4):
                print(bcolors.WARNING + "Zly format!" + bcolors.ENDC)
            else:
                break

        counter = counter + 1

    wyczysc()
    print(bcolors.FAIL + "Nie udalo sie! Kod to: \n" + bcolors.FAIL)
    print(bcolors.WHITE + "(1) Sprobuj jeszcze raz\n" + bcolors.ENDC)
    print(bcolors.WHITE + "(2) Menu\n" + bcolors.ENDC)

    while True:
        match input():
            case "1":
                startgry()
            case "2":
                main()
            case _:
                continue
    

def wyczysc():
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")

def czekaj(sek):
    if os.name == "nt":
        os.system(f"timeout /t {sek} /nobreak > nul")
    else:
        os.system(f"sleep {sek}")

main()

