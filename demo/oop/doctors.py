from abc import ABC, abstractmethod


class Doctor(ABC):
    def __init__(self, name, mobile, dept):
        self.name = name
        self.mobile = mobile
        self.dept = dept

    def change(self, *, mobile=None, dept=None):
        if mobile is not None:
            self.mobile = mobile

        if dept is not None:
            self.dept = dept

    @abstractmethod
    def getpay(self):
        pass


class ResidentDoctor(Doctor):
    def __init__(self, name, mobile, dept, salary):
        super().__init__(name, mobile, dept)
        self.salary = salary

    def getpay(self):
        return self.salary


class ConsultantDoctor(Doctor):
    def __init__(self, name, mobile, dept, visits, charge):
        super().__init__(name, mobile, dept)
        self.visits = visits
        self.charge = charge

    def getpay(self):
        return self.visits * self.charge

r = ResidentDoctor("Dr. James", "3994324343", "card", 200000)
r.change(mobile = "9988887755")
print(r.getpay())
