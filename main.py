from course import Course
from student import Student, show_all_students

print("=== School Management System ===")

name = input("Enter student name: ")
roll = input("Enter student roll: ")
password = input("Enter student password: ")

student = Student(name, roll, password)

num_courses = int(input("How many courses to enroll? "))

for i in range(num_courses):
    course_name = input(f"Enter course {i + 1} name: ")
    course = Course(course_name)
    student.enroll_course(course)

# Show all students from file
show_all_students()

# Show password using getter
print("\nStudent Password :", student.get_password())
