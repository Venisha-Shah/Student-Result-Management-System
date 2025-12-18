# ===== Student Result Management System =====

# Dictionary to store student data
students = {}

# Function to calculate grade based on average marks
def calculate_grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B+"
    elif avg >= 60:
        return "B"
    elif avg >= 50:
        return "C"
    else:
        return "F"

# Function to add new student
def add_student():
    student_id = input("Enter Student ID: ")
    if student_id in students:
        print("Student ID already exists!")
        return
    name = input("Enter Student Name: ")
    marks = []
    num_subjects = int(input("Enter number of subjects: "))
    for i in range(num_subjects):
        while True:
            try:
                mark = float(input(f"Enter marks for subject {i+1}: "))
                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("Marks should be between 0 and 100.")
            except:
                print("Invalid input. Enter a number.")
    students[student_id] = {"name": name, "marks": marks}
    print("Student Added Successfully!\n")

# Function to update student marks
def update_marks():
    student_id = input("Enter Student ID to update: ")
    if student_id not in students:
        print("Student not found!")
        return
    marks = []
    num_subjects = len(students[student_id]["marks"])
    for i in range(num_subjects):
        while True:
            try:
                mark = float(input(f"Enter new marks for subject {i+1}: "))
                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("Marks should be between 0 and 100.")
            except:
                print("Invalid input. Enter a number.")
    students[student_id]["marks"] = marks
    print("Marks Updated Successfully!\n")

# Function to delete student record
def delete_student():
    student_id = input("Enter Student ID to delete: ")
    if student_id in students:
        del students[student_id]
        print("Student Record Deleted!\n")
    else:
        print("Student not found!")

# Function to display single student
def display_student(student_id):
    student = students[student_id]
    total = sum(student["marks"])
    average = total / len(student["marks"])
    grade = calculate_grade(average)
    print(f"ID: {student_id}, Name: {student['name']}, Marks: {student['marks']}, Total: {total}, Average: {average:.2f}, Grade: {grade}")

# Function to display all students
def display_all_students():
    if not students:
        print("No students in the system.\n")
        return
    for student_id in students:
        display_student(student_id)
    print()

# Function to search student
def search_student():
    student_id = input("Enter Student ID to search: ")
    if student_id in students:
        display_student(student_id)
    else:
        print("Student not found!")

# Main Menu
def main_menu():
    while True:
        print("===== Student Result Management System =====")
        print("1. Add New Student")
        print("2. Update Student Marks")
        print("3. Delete Student Record")
        print("4. Display All Student Reports")
        print("5. Search Student")
        print("6. Exit")
        
        choice = input("Enter your choice (1-6): ")
        print()
        
        if choice == "1":
            add_student()
        elif choice == "2":
            update_marks()
        elif choice == "3":
            delete_student()
        elif choice == "4":
            display_all_students()
        elif choice == "5":
            search_student()
        elif choice == "6":
            print("Exiting Program. Goodbye!")
            break
        else:
            print("Invalid Choice! Try again.\n")

# Run the program
main_menu()