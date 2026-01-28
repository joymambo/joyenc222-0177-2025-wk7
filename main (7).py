class Employee:
    def __init__(self, name, age, serviceYear, salary):
        self.name = name
        self.age = age
        self.serviceYear = serviceYear
        self.salary = salary

    def getName(self):
        return self.name

    def getAge(self):
        return self.age

    def getServiceYear(self):
        return self.serviceYear

    def getSalary(self):
        return self.salary

    def __del__(self):
        pass

emp1 = Employee("Alice", 30, 5, 75000)
print(emp1.getName())
print(emp1.getAge())
print(emp1.getServiceYear())
print(emp1.getSalary())