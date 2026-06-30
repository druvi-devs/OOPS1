'''Create a Vehicle class with attributes like color, speed, and type, and 
implement methods to display vehicle information and calculate the time it takes 
to travel a certain distance.'''
class vehicle:
    def __init__(self,color,speed,type):
        self.color = color
        self.speed = speed
        self.type = type
    def display(self):
        print("The color of the vehicle:",self.color)
        print("The speed of the vehicle:",self.speed, "Km/h")
        print("The type of the vehicle:",self.type)
    def travel_time(self,distance):
        time = distance/self.speed
        print("Time to travel",distance,"km",time,"Hours)")
car1 = vehicle("Blue",60,"Car")
car1.display()
car1.travel_time(120)
print()

'''Design an Employee class with attributes such as name, age, and salary, and 
include methods to display employee details and calculate the employee's bonus 
based on their salary.'''
class Employee:
    def __init__(self, name, age, salary):
        self.name = name
        self.age = age
        self.salary = salary

    def display(self):
        print("Employee Name :", self.name)
        print("Age:", self.age)
        print("Salary:", self.salary)

    def bonus(self):
        bonus = self.salary * 0.10    
        print("Bonus:", bonus)


emp1 = Employee("Pravs", 25, 80000)

emp1.display()
emp1.bonus()
print()

'''Develop a BankAccount class with attributes like account number, 
account holder's name, and balance, and implement methods to deposit and 
withdraw money, displaying the updated balance after each transaction.'''
class BankAccount:
    def __init__(self,accnum,name,balance):
        self.accnum = accnum
        self.name = name
        self.balance = balance
    def display(self):
        print("Account Number:",self.accnum)
        print("Account Holder:",self.name)
        print("Updated Balance:",self.balance)
    def deposit(self,amount):
        self.balance += amount
        print("Update balance:",self.balance)
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Updated balance=",self.balance)
        else:
            print("Insufficient balance")
accnum = int(input("Enter account number:"))
name = input("Enter account holder name:")
balance = float(input("Enter initial balance:"))

ex = BankAccount(accnum,name,balance)
ex.display()

amount = float(input("Enter deposit amount:"))
ex.deposit(amount)

amount = float(input("Enter the amount you want to withdraw:"))
ex.withdraw(amount)