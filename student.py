class Student:
    def __init__(self, name, roll, password):
        self.name = name
        self.roll = roll
        self.courses = []
        self.__password = password

    # Enroll student in a course
    def enroll_course(self, course):
        self.courses.append(course.course_name)

        # Save data to file
        with open("students.txt", "a") as file:
            file.write(
                f"Name: {self.name}, Roll: {self.roll}, Course: {course.course_name}\n"
            )

        print("Student enrolled successfully!")

    # Getter method
    def get_password(self):
        return self.__password


# Function to read file data
def show_all_students():
    try:
        with open("students.txt", "r") as file:
            print("\n--- All Enrolled Students ---")
            for line in file:
                print(line.strip())
    except FileNotFoundError:
        print("No student data found.")
