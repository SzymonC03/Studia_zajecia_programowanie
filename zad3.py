def zad3(x: int) -> bool:
    return True if x % 2 == 0 else False


parzysta = zad3(6)
nieparzysta = zad3(9)

print("Liczba parzysta" if parzysta else "Liczba nieparzysta")
print(nieparzysta)
print(parzysta)
