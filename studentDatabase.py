import utils.transport
import utils.session
class StudentDatabase:
    __student_list = []

    @classmethod
    def add_student(cls, student):
        cls.__student_list.append(student)
        
    @classmethod
    def get_all_students(cls):
        return cls.__student_list
    

    @classmethod
    def find_student_by_id(cls, student_id):
        for student in cls.__student_list:
            if student._Student__student_id == student_id:
                return student
        return None
    



class Student:
    def __init__(self, student_id, name, department, is_enrolled):
        self.__student_id = student_id
        self.__name = name
        self.__department = department
        self.is_enrolled = is_enrolled

        StudentDatabase.add_student(self)

    def enroll_student(self):
        if not self.is_enrolled:
            self.is_enrolled = True
            print(f"{self.__name} has been enrolled.")
        else:
            print(f"{self.__name} is already enrolled.")
    
    def drop_student(self):
        if self.is_enrolled:
            self.is_enrolled = False
            print(f"{self.__name} has been dropped.")
        else:
            print(f"{self.__name} is not enrolled.")

    def view_student_info(self):
        status = "Enrolled" if self.is_enrolled else "Not Enrolled"
        print(f"Student ID: {self.__student_id}")
        print(f"Name: {self.__name}")
        print(f"Department: {self.__department}")
        print(f"Status: {status}")


s1 = Student(1, "Alice", "Computer Science", False)
s2 = Student(2, "Bob", "Mathematics", True) 
s3 = Student(3, "Charlie", "Physics", False)
s4 = Student(4, "David", "Chemistry", True)
s5 = Student(5, "Eve", "Biology", True)
s6 = Student(6, "Frank", "History", True)



def menu():
    print("\n")
    print("============== Welcome to Student Management System ==============")
    print("\n")
    print("1. View All Students")
    print("2. Enroll Student")
    print("3. Drop Student")
    print("4. Exit \n")
    

    choice = input("Choice an option(1-4): ")
    print("\n")

    if choice == "1":
        student = StudentDatabase.get_all_students()
        if not student:
            print("No students found.")
        else:
            for i in student:
                i.view_student_info()
                print("\n")
    
    elif choice == "2":
        try:
            student_id = int(input("Enter Student ID to enroll: "))
            student = StudentDatabase.find_student_by_id(student_id)
            if student:
                student.enroll_student()
                print("\n")
            else:
                print("Invalid Student ID.")
        except ValueError:
            print("Please enter a valid Student ID.")

    elif choice == "3":
        try:
            student_id = int(input("Enter Student ID to drop: "))
            student = StudentDatabase.find_student_by_id(student_id)
            if student:
                student.drop_student()
                print("\n") 
            else:
                print("Invalid Student ID.")
        except ValueError:
            print("Please enter a valid Student ID.")
            
    elif choice == "4":
        print("Existing The Program")
        print("\n")
        return
    else:
        print("Invalid choice. Please try again.")

menu()