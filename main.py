students = {}

def menu():
    print("\n==== STUDENT MANAGEMENT SYSTEM ====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Top Student")
    print("4. Class Average")
    print("5. Search")
    print("6. Delete")
    print("7. Exist")

def add_student():
    name = input("\nEnter student name: ").strip().title()

    mark1 = float(input("Enter mark 1: "))
    if mark1 < 0 or mark1 > 100:
        print("Please enter a valid mark!")
        return

    mark2 = float(input("Enter mark 2: "))
    if mark2 < 0 or mark2 > 100:
        print("Please enter a valid mark!")
        return

    mark3 = float(input("Enter mark 3: "))
    if mark3 < 0 or mark3 > 100:
        print("Please enter a valid mark!")
        return

    students[name] = [mark1, mark2, mark3]

    print("\nStudent added successfully!\n")

def get_grade(avg):

    if avg >= 75:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 50:
        return "D"
    else:
        return "F"

def view_students():

    if not students:
        print("\nNo students found.")
        return
    
    for name, marks in students.items():

        average = sum(marks) / len(marks)

        grade = get_grade(average)

        print("\nName:", name)
        print("Marks:", marks)
        print(f"Average: {average:.2f}")
        print("Grade:", grade)

def top_student():

    if not students:
        print("\nNo students found.")
        return

    top_student = max(students, key = lambda name: sum(students[name]) / len(students[name])) 
    top_marks = students[top_student]
    top_average = sum(top_marks) / len(top_marks)

    print(f"\nTop student is {top_student} with an average of {top_average}")

def class_avarage():

    if not students:
        print("\nNo students found.")
        return
    
    all_marks = []

    for marks in students.values():
        all_marks.extend(marks)

    class_avg = sum(all_marks) / len(all_marks)

    print(f"\nClass Average: {class_avg:.2f}")

def search_student():

    student_name = input("\nEnter the name of the student you want to search for: ").strip().title()

    if student_name in students:
        print(f"\nFound student!")

        marks = students[student_name]

        average = sum(marks) / len(marks)
        grade = get_grade(average)

        print("Name:", student_name)
        print("Marks:", marks)
        print(f"Average: {average:.2f}")
        print("Grade:", grade)

    else:
        print(f"{student_name} doesn't exist.")

def delete_student():

    name = input("Enter student name you want to delete: ").strip().title()

    if name in students:

        confirm = input(f"Are you sure you want to delete {name}? (y/n): ")

        if confirm.lower() == "y":
            del students[name]
            print(f"\n{name} deleted successfully.")
        else:
            print("Deletion cancelled.")

    else:
        print(f"{name} doesn't exist.")

while True:
    menu()
    option = int(input("\nEnter your option: "))

    if option == 1:
        add_student()
    elif option == 2:
        view_students()
    elif option == 3:
        top_student()
    elif option == 4:
        class_avarage()
    elif option == 5:
        search_student()
    elif option == 6:
        delete_student()
    elif option == 7:
        print("\nThank you, Bye!")
        break
    else:
        print("\nPlease enter a valid option.")