# student_dashboard.py

class Person:
    """Base class for a person."""
    def __init__(self, name):
        self.name = name


class Student(Person):
    """Student class inheriting from Person. Stores marks and computes average."""
    def __init__(self, name):
        super().__init__(name)
        self.marks = []

    def add_mark(self, mark):
        """Add a mark to the student's record."""
        try:
            if not isinstance(mark, (int, float)):
                raise ValueError("Mark must be a number.")
            if mark < 0 or mark > 100:
                raise ValueError("Mark must be between 0 and 100.")
            self.marks.append(mark)
        except ValueError as e:
            print(f"Error adding mark for {self.name}: {e}")

    def average(self):
        """Calculate the student's average marks."""
        try:
            if not self.marks:
                raise ZeroDivisionError("No marks available to calculate average.")
            return sum(self.marks) / len(self.marks)
        except ZeroDivisionError as e:
            print(f"Error for {self.name}: {e}")
            return None


class StudentDashboard:
    """Dashboard to manage multiple students and their marks."""
    def __init__(self):
        self.students = {}

    def add_student(self, student_name):
        if student_name in self.students:
            print(f"Student '{student_name}' already exists.")
        else:
            self.students[student_name] = Student(student_name)
            print(f"Student '{student_name}' added successfully.")

    def add_mark(self, student_name, mark):
        if student_name not in self.students:
            print(f"Student '{student_name}' not found. Please add the student first.")
        else:
            self.students[student_name].add_mark(mark)

    def get_average(self, student_name):
        if student_name not in self.students:
            print(f"Student '{student_name}' not found.")
            return None
        else:
            return self.students[student_name].average()

    def display_dashboard(self):
        print("\n--- Student Marks Dashboard ---")
        for name, student in self.students.items():
            avg = student.average()
            avg_display = f"{avg:.2f}" if avg is not None else "N/A"
            print(f"{name}: Marks={student.marks}, Average={avg_display}")
        print("--------------------------------\n")


# Example usage
if __name__ == "__main__":
    dashboard = StudentDashboard()

    # Adding students
    dashboard.add_student("Alice")
    dashboard.add_student("Bob")
    dashboard.add_student("Alice")  # duplicate test

    # Adding marks
    dashboard.add_mark("Alice", 90)
    dashboard.add_mark("Alice", 80)
    dashboard.add_mark("Alice", "bad input")  # invalid mark
    dashboard.add_mark("Bob", 70)
    dashboard.add_mark("Charlie", 85)  # student not added yet

    # Display dashboard
    dashboard.display_dashboard()

    # Get averages
    print("Alice's Average:", dashboard.get_average("Alice"))
    print("Bob's Average:", dashboard.get_average("Bob"))
    print("Charlie's Average:", dashboard.get_average("Charlie"))
