def zad6(x: list, y: list) -> list:
    unikat = list(set(x + y))
    return [liczba**3 for liczba in unikat]


x = list(range(10))
y = list(range(10))

print(x + y)
print(zad6(x, y))
