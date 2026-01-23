def zad5(lista: list, x: int) -> bool:
    return True if x in lista else False


lista = list(range(20))

print(zad5(lista, 21))
print(zad5(lista, 4))
