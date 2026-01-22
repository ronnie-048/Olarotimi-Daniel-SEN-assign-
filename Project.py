class StudentResultManagementSystem:
    def __init__(self, name, matric_number, score):
        self.name = name
        self.matric_number = matric_number
        self.score = score

    def calculate_grade(self):
        if self.score >= 70:
            return "A"
        elif self.score >= 60:
            return "B"
        elif self.score >= 50:
            return "C"
        elif self.score >= 45:
            return "D"
        else:
            return "F"

    def display_result(self):
        print("Student Name:", self.name)
        print("Matric Number:", self.matric_number)
        print("Score:", self.score)
        print("Grade:", self.calculate_grade())


# Main Program
name = "Olarotimi " \
"Daniel"
matric_number = "24/15179"
score = 75

student = StudentResultManagementSystem(name, matric_number, score)
student.display_result()