from zad3klasy.Flat import Flat
from zad3klasy.House import House

flat = Flat(area=5, rooms=1, price=9999999, address="Tychy, ul. Jaracza 420", floor=1)
house = House(
    area=150,
    rooms=6,
    price=500000,
    address="Katowice, ul. Piernika Starego Wielkodusznego 1",
    plot=500,
)

print(flat)
print(house)
