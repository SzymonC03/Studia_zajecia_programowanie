def zad1(imiona):
    if len(imiona) != 5:
        print("Proszę podać 5 imion, nie mniej, nie więcej")
        return
    for imie in imiona:
        print(imie)


lista = ["Szymon", "Paweł", "Norbert", "Szymon2", "Mei"]

zad1(lista)
