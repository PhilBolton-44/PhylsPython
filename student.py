class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.grades = {}  # Dictionary: subject -> marks

    def add_grade(self, subject, marks):
        self.grades[subject] = marks

    def calculate_average(self):
        if self.grades:
            return sum(self.grades.values()) / len(self.grades)
        return 0

    def get_grade(self):
        avg = self.calculate_average()
        if avg >= 80:
            return "A"
        elif avg >= 70:
            return "B"
        elif avg >= 60:
            return "C"
        elif avg >= 50:
            return "D"
        else:
            return "Fail"


student = Student("Phil Bolton", "S12345")
student.add_grade("Math", 75)
student.add_grade("Science", 82)
student.add_grade("History", 60)

print("Student:", student.name)
print("Average Marks:", student.calculate_average())
print("Final Grade:", student.get_grade())
