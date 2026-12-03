from datetime import date


class Employee:
    company = "Acme"
    headcount = 0

    def __init__(self, name, role, salary):
        self.name = name
        self.role = role
        self.salary = salary
        Employee.headcount += 1

    @classmethod
    def from_string(cls, text):
        name, role, salary = [part.strip() for part in text.split(",")]
        return cls(name, role, int(salary))

    @staticmethod
    def is_working_day(day):
        return day.weekday() < 5


e1 = Employee("Ana", "Developer", 5000)
e2 = Employee.from_string("Ben, Tester, 4200")

print(e2.name, e2.role, e2.salary)
print(Employee.headcount)
print(e1.company, e2.company)

Employee.company = "Globex"
print(e1.company, e2.company)

e2.company = "Initech"
print(e1.company, e2.company, Employee.company)

print(Employee.is_working_day(date(2026, 11, 23)))
print(Employee.is_working_day(date(2026, 11, 28)))