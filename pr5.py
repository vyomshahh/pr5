class Person:
    def __init__(self, name, age):
        self.name=name
        self.age=age
    def dis(self):
        print(self.name)
        print(self.age)

class Employee:
    def __init__(self,emp_id, name, age, salary):
        self.__emp_id= emp_id
        self.name=name
        self.age=age
        self.__salary=salary
    def get_details(self):
        print(f"Employee ID: {self.__emp_id}")
        print(f"Employee salary: {self.__salary}")
        
    def set_emp(self,emp_id,salary):
        self.__emp_id=emp_id
        self.__salary=salary

class Manager(Employee):
    def __init__(self,emp_id, name, age, salary,department):
        self.department= department
class Developer(Employee):
    def __init__(self,emp_id, name, age, salary,prog_lang):
            self.prog_lang= prog_lang





print( )
print("Python OOP Project:- Employee Management System")
print( )

while True:
    print("Select An Option:")
    print("1. Create A Person")
    print("2. Create An Employee")
    print("3. Create A Manager")
    print("4. Create A Developer")
    print("5. Show Details")
    print("6. Exit")
    print( )
    choice=int(input("Enter Your Choice: "))
    print( )
    
    if choice==1:
        name = input("Enter name: ")
        print( )
        age = int(input("Enter Age: "))
        Person(name, age)
        print( )
        print(f"Person created with Name:{name} and Age:{age}")
    
    elif choice==2:
        id_emp=int(input("Enter Employee ID: "))
        emp_name=input("Enter Employee Name: ")
        emp_age=int(input("Enter Employee Age: "))
        salary_emp=int(input("Enter Employee Salary: "))
    
        Employee(id_emp,emp_name,emp_age,salary_emp)
        print( )
        print(f"Employee created with ID: {id_emp}, Name: {emp_name}, Age: {emp_age} and Salary: ${salary_emp}")
        print( )
    elif choice==3:
        id_man=int(input("Enter Manager ID: "))
        man_name=input("Enter Manager Name: ")
        man_age=int(input("Enter Manager Age: "))
        salary_man=int(input("Enter Manager Salary: "))
        man_department= input("Enter Department: ")
        
        Manager(id_man,man_name,man_age,salary_man,man_department)
        print( )
        print(f"Manager created with ID: {id_man}, Name: {man_name}, Age: {man_age}, Salary: ${salary_man} and Department: {man_department}")
        print( )
    elif choice==4:
        id_dev=int(input("Enter Developer ID: "))
        dev_name=input("Enter Developer Name: ")
        dev_age=int(input("Enter Developer Age: "))
        salary_dev=int(input("Enter Developer Salary: "))
        program_lang=input("Enter Programming Language: ")        
        Developer(id_dev,dev_name,dev_age,salary_dev,program_lang)
        print( )
        print(f"Developer created with ID: {id_dev}, Name: {dev_name}, Age: {dev_age}, Salary: ${salary_dev} and Programming Language: {program_lang}")
        print( )

    elif choice==5:
            print("Choose details to show:")
            print("1. Person")
            print("2. Employee")
            print("3. Manager")
            print( )
            choice = int(input("Please Enter Your Choice:"))
            print( )

            if choice==1:
                print(f"Person details: Name: {name}, Age: {age}")
            elif choice==2:
                print(f"Employee details: Name: {emp_name}, Age: {emp_age}, ID: {id_emp}, Salary: {salary_emp}")
            elif choice==3:
                print(f"Manager details: Name: {man_name}, Age: {man_age}, ID: {id_man}, Salary: {salary_man}, Department: {man_department}")
            elif choice==3:
                print(f"Developer details: Name: {dev_name}, Age: {dev_age}, ID: {id_dev}, Salary: {salary_dev}, Programming Language: {program_lang}")
    elif choice==6:
        print("Thank You For Using Employee Management System!")
        break