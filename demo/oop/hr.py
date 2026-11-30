class Employee:
    def __init__(self, name, salary):
        self.__name = name
        self.__salary = salary

    def set_name(self, name):
        self.__name = name

    def show(self):
        print(self.__name)
        print(self.__salary)

    def get_salary(self):
        return self.__salary


class Manager(Employee):
    def __init__(self, name, salary, hra):
        super().__init__(name, salary)
        self.__hra = hra

    def show(self):  # Overrides show()
        super().show()
        print(self.__hra)

    def get_salary(self):
        return super().get_salary() + self.__hra

    def set_hra(self, hra):
        self.__hra = hra


m = Manager("Henry", 50000, 20000)
m.set_name("Hillary")
m.set_hra(25000)
m.show()
print(m.get_salary())
