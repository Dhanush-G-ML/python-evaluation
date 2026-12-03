from abc import ABC, abstractmethod


class Employee(ABC):
    def __init__(self, name):
        self.name = name

    @property
    @abstractmethod
    def kind(self):
        pass

    @abstractmethod
    def monthly_pay(self):
        pass

    def payslip(self):
        return f"{self.name} ({self.kind}): {self.monthly_pay():.2f}"


class SalariedEmployee(Employee):
    kind = "salaried"

    def __init__(self, name, annual_salary):
        super().__init__(name)
        self.annual_salary = annual_salary

    def monthly_pay(self):
        return self.annual_salary / 12


class HourlyEmployee(Employee):
    kind = "hourly"

    def __init__(self, name, rate, hours):
        super().__init__(name)
        self.rate = rate
        self.hours = hours

    def monthly_pay(self):
        regular_hours = min(self.hours, 160)
        overtime_hours = max(self.hours - 160, 0)

        return (regular_hours * self.rate) + (overtime_hours * self.rate * 1.5)


class CommissionEmployee(Employee):
    kind = "commission"

    def __init__(self, name, base, sales, rate):
        super().__init__(name)
        self.base = base
        self.sales = sales
        self.rate = rate

    def monthly_pay(self):
        return self.base + (self.sales * self.rate)


class Payroll:
    def __init__(self, employees):
        self.employees = employees

    def total(self):
        return sum(employee.monthly_pay() for employee in self.employees)

    def report(self):
        lines = [employee.payslip() for employee in self.employees]
        lines.append(f"TOTAL: {self.total():.2f}")
        return "\n".join(lines)


try:
    Employee("Nobody")
except TypeError:
    print("TypeError: Employee is abstract")


staff = [
    SalariedEmployee("Ana", 48000),
    HourlyEmployee("Ben", 20, 170),
    CommissionEmployee("Chloe", 1500, 20000, 0.05),
]

print(Payroll(staff).report())