class Employee:
    name='Tuhin'
    salary= 15000
    def greet(self):
        print("Good morning")
    def display(self):
        print(f"The employee name :{self.name}  Salary :{self.salary} ")    
tuhin = Employee()
tuhin.greet()
tuhin.display()