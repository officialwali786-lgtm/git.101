# class Car:
#     colour = "blue"
#     brand = "ford"

# car1 = Car()
# car2 = Car()
# print(car1.colour)
# print(car2.brand)  


# #constructer and initi 
# class student:
#     def __init__(self,fullname):
#         self.name = fullname
#         print("adding new student in databse")
#         pass
# s1 = student


#main Class - BankAccount
#sub - Saving Account - ,current Account ,Loan Account
#savings account - cannot withdraw more than 30k, intreest
#rate- 6%
#Current Account - can withdraw any amount
#CA - interest rate 2% , cannot deposit more than 300k
#loan account - cannotwithdraw

class student:
    def __init__(self,name , grade):#methods
        self.name = name
        self.grade = grade #attribute and propertiee
#self parameter are used to build connection between class and object

    def student_detail(self):
        print(f"{self.name}is in class {self.grade}")


student_1 = student("wali" , 10)
print(student_1.name , student_1.grade)
student_2 = student("ali" , 9)
print(student_2.name , student_2.grade)

student_1.student_detail()

 