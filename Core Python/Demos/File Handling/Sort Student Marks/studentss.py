#Create a list of student objects and arrange them according to marks without using sort().
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def display(self):
        print(self.name, self.marks)

students = [
    Student("Amit", 85),
    Student("Rahul", 65),
    Student("Priya", 92),
    Student("Sneha", 75)
]


try:
    with open("students.txt", "w") as f:
        for s in students:
            f.write(s.name + "," + str(s.marks) + "\n")

    print("Student details saved successfully.")

except IOError:
    print("Error while writing file.")
try:
    students = []

    with open("students.txt", "r") as f:
        for line in f:
            name, marks = line.strip().split(",")
            students.append(Student(name, int(marks)))

 
    n = len(students)

    for i in range(n):
        for j in range(n - i - 1):
            if students[j].marks > students[j + 1].marks:
                students[j], students[j + 1] = students[j + 1], students[j]

    print("\nStudents arranged according to marks:")

    for s in students:
        s.display()

except FileNotFoundError:
    print("File not found.")

except ValueError:
    print("Invalid data in file.")

except IOError:
    print("Error while reading file.")
