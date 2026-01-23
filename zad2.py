from zad2klasy.Book import Book
from zad2klasy.Employee import Employee
from zad2klasy.Library import Library
from zad2klasy.Order import Order
from zad2klasy.Student import Student

l1 = Library("Gdańsk", "ul. Długa 15", "80-001", "10-18", "583012233")
l2 = Library("Wrocław", "Rynek 2", "50-111", "09-20", "713445566")

b1 = Book(l1, "1961", "Stanisław", "Lem", 210)
b2 = Book(l1, "1996", "Wisława", "Szymborska", 120)
b3 = Book(l2, "1954", "J.R.R.", "Tolkien", 420)
b4 = Book(l2, "2014", "Olga", "Tokarczuk", 912)
b5 = Book(l1, "1977", "Stephen", "King", 450)

e1 = Employee(
    "Marek",
    "Jankowski",
    "2010",
    "1975",
    "Gdańsk",
    "ul. Morska 5",
    "81-222",
    "601998772",
)
e2 = Employee(
    "Katarzyna",
    "Wójcik",
    "2022",
    "1998",
    "Wrocław",
    "ul. Świdnicka 10",
    "50-200",
    "505443221",
)
e3 = Employee(
    "Tomasz", "Mazur", "2019", "1992", "Gdańsk", "ul. Polna 3", "80-500", "722334455"
)

s1 = Student("Alicja Bąk", [85, 92, 78])
s2 = Student("Michał Król", [60, 45, 90])
s3 = Student("Zofia Sas", [100, 95, 98])

o1 = Order(e1, s1, [b1, b5], "2025-02-10")
o2 = Order(e2, s3, [b2, b3, b4], "2025-02-12")

print("ZAMÓWIENIE NR 1")
print(o1)
print("\n" + "=====" * 21 + "\n")
print("ZAMÓWIENIE NR 2")
print(o2)
