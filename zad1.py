import statistics


class Student:
    def __init__(self, name: str, marks: list):
        self.name = name
        self.marks = marks

    def zad1(self) -> bool:
        mean = statistics.mean(self.marks)
        return True if mean > 50 else False


student1 = Student("Szymon", [59, 90, 10, 51])
student2 = Student("Paweł", [1, 33, 7, 80])

print(student1.zad1())
print(student2.zad1())
