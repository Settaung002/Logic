class Student:
    def __init__(self):
        print('\n')
        print('******Welcome Student********')
        
        self.name = str (input('Enter Your Name : '))
        self.age = int(input('Enter Your Age : '))
        self.room = str (input('Enter Your Class : '))

    def grading(self):
        subject_1 = int(input('Enter Your sub_1 mark : '))
        subject_2 = int(input('Enter your sub 2 mark : '))
        subject_3 = int(input('Enter your sub 3 mark : '))

        self.total_mark = subject_1 + subject_2 + subject_3
        self.final_mark = self.total_mark / 3

        if 90 <= self.final_mark <= 100:
            self.grade = "A*"
        elif 80 <= self.final_mark < 90:
            self.grade = "A"
        elif 70 <= self.final_mark < 80:
            self.grade = "B"
        elif 50 <= self.final_mark < 70:
            self.grade = "C"
        elif 45 <= self.final_mark < 50:
             self.grade = "Pass"
        else:
            self.grade = "Fail"


    def result(self):
        print("**************************\n")
        print("*****Student Result******")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")   `
        print(f"Class: {self.room}")
        print(f"Total Mark: {self.total_mark}")
        print(f"Average Mark: {self.final_mark:.2f}")
        print(f"Grade: {self.grade}")

student1 = Student()
student1.grading()
student1.result()
      

    