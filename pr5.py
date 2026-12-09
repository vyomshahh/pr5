print( )
print("Python oop project:Employee Management System")
print( )


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Employee(Person):
    def __init__(self, name, age,  employee_id, salary):
        super().__init__(name, age,)
        self.employee_id = employee_id
        self.salary = salary

class Manager(Employee):
    def __init__(self, name, age,employee_id,salary, department):
        super().__init__(name, age,employee_id,salary)
        self.department = department
    



while True:
    print("Choose an option:")
    print("1.Create a person ")
    print("2.Create an employee ")
    print("3.Create a manager ")
    print("4.Show details") 
    print("5. Exit")
    print( )
    
    choice = int(input("Please Enter Your Choice:"))
    print()


    if choice < 1 or choice > 5:
        print("Invalid choice, Enter valid choice!")
        continue

    elif choice == 1:
        name = input("Enter name: ")
        age = int(input("Enter age: "))
        person = Person(name, age)
        print()
        print(f"Person created with name :{person.name} and age: {person.age}!")
        print()

    elif choice == 2:
        name = input("Enter name: ")
        age = int(input("Enter age: "))
        employee_id = input("Enter employee ID: ")
        salary = float(input("Enter salary: "))
        employee = employee(name, age, employee_id, salary)
        print()
        print(f"Employee created with name :{employee.name} ,age: {employee.age} ,id: {employee.employee_id} ,salary: {employee.salary}!")
        print()

    elif choice == 3:
        name = input("Enter name: ")
        age = int(input("Enter age: "))
        employee_id = input("Enter employee ID: ")
        salary = float(input("Enter salary: "))
        department = input("Enter department: ")
        manager = Manager(name, age, employee_id, salary, department)
        print()
        print(f"Manager created with name :{manager.name} ,age: {manager.age} ,id: {manager.employee_id} ,salary: {manager.salary} ,department: {manager.department}!")
        print()

    elif choice == 4:

        print("Choose Details To Show:")
        print()
        print("1. Person")
        print("2. Employee")
        print("3. Manager")
        print()

        choice = int(input("Please Enter Your Choice:"))
        print()

        if choice==1:
            print(f"Person details: Name: {person.name}, Age: {person.age}")
        elif choice==2:
            print(f"Employee details: Name: {employee.name}, Age: {employee.age}, ID: {employee.employee_id}, Salary: {employee.salary}")
        elif choice==3:
            print(f"Manager details: Name: {manager.name}, Age: {manager.age}, ID: {manager.employee_id}, Salary: {manager.salary}, Department: {manager.department}")

    elif choice == 5:
        print("Thank You For Using Employee Management System!")
        break