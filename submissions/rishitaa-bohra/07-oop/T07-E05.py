class Thermometer:
    def __init__(self, celsius=20.0):
        self.__reading_count = 0
        self.celsius = celsius

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("Temperature below absolute zero")

        self._celsius = value
        self.__reading_count += 1

    @property
    def fahrenheit(self):
        return (self.celsius * 9 / 5) + 32

    @fahrenheit.setter
    def fahrenheit(self, value):
        self.celsius = (value - 32) * 5 / 9

    @property
    def kelvin(self):
        return round(self.celsius + 273.15, 2)

    @property
    def reading_count(self):
        return self.__reading_count


t = Thermometer(25)

print(t.celsius, t.fahrenheit, t.kelvin)

t.fahrenheit = 212
print(t.celsius)

try:
    t.celsius = -300
except ValueError as err:
    print("Error:", err)

try:
    t.kelvin = 10
except AttributeError:
    print("kelvin is read-only")

print(t.reading_count)
print(hasattr(t, "__reading_count"))