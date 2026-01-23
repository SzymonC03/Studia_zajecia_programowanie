def zad2_1(lista_liczb):
    lista = []
    for liczba in lista_liczb:
        lista.append(liczba * 2)
    return lista


def zad2_2(lista_liczb):
    return [liczba * 2 for liczba in lista_liczb]


lista = [42, 69, 67, 420, 2003]

wynik_for = zad2_1(lista)
print(f"for wynik: {wynik_for}")

wynik_skladana = zad2_2(lista)
print(f"lista składana wynik): {wynik_skladana}")
