import csv
import os

FILE_NAME = "students.csv"

# Create CSV file if it does not exist
def create_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Roll Number", "Name", "Marks"])


# Read student records
def load_students():
    create_file()
    students = []

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                row["Marks"] = float(row["Marks"])
                students.append(row)
            except ValueError:
                continue

    return students


# Save student records
def save_students(students):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["Roll Number", "Name", "Marks"]
        )
        writer.writeheader()
        writer.writerows(students)


# Add student
def add_student(students):
    roll = input("Enter Roll Number: ")

    for student in students:
        if student["Roll Number"] == roll:
            print("Roll Number already exists!")
            return

    name = input("Enter Student Name: ")

    try:
        marks = float(input("Enter Marks: "))
        if not 0 <= marks <= 100:
            print("Marks must be between 0 and 100.")
            return
    except ValueError:
        print("Invalid marks!")
        return

    students.append({
        "Roll Number": roll,
        "Name": name,
        "Marks": marks
    })

    save_students(students)
    print("Student Added Successfully!")


# View students
def view_students(students):
    if not students:
        print("No student records found.")
        return

    print("\n--- Student Records ---")

    for student in students:
        print("Roll Number:", student["Roll Number"])
        print("Name:", student["Name"])
        print("Marks:", student["Marks"])
        print("----------------------")


# Search student
def search_student(students):
    roll = input("Enter Roll Number to Search: ")

    for student in students:
        if student["Roll Number"] == roll:
            print("Student Found!")
            print("Name:", student["Name"])
            print("Marks:", student["Marks"])
            return

    print("Student Not Found!")


# Update student
def update_student(students):
    roll = input("Enter Roll Number to Update: ")

    for student in students:
        if student["Roll Number"] == roll:
            name = input("Enter New Name: ")
            marks = input("Enter New Marks: ")

            if name:
                student["Name"] = name

            if marks:
                try:
                    new_marks = float(marks)
                    if not 0 <= new_marks <= 100:
                        print("Marks must be between 0 and 100.")
                        return
                    student["Marks"] = new_marks
                except ValueError:
                    print("Invalid marks!")
                    return

            save_students(students)
            print("Student Updated Successfully!")
            return

    print("Student Not Found!")


# Delete student
def delete_student(students):
    roll = input("Enter Roll Number to Delete: ")

    for student in students:
        if student["Roll Number"] == roll:
            students.remove(student)
            save_students(students)
            print("Student Deleted Successfully!")
            return

    print("Student Not Found!")


# Main program
def main():
    students = load_students()

    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter Your Choice: ")

        if choice == "1":
            add_student(students)

        elif choice == "2":
            view_students(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            update_student(students)

        elif choice == "5":
            delete_student(students)

        elif choice == "6":
            print("Thank You!")
            break

        else:
            print("Invalid Choice! Try Again.")


if __name__ == "__main__":
    main()