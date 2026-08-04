import os

FILENAME = "students.txt"


# ---------------- FILE FUNCTIONS ---------------- #

def load_students():
    students = []

    if os.path.exists(FILENAME):
        with open(FILENAME, "r") as file:
            for line in file:
                data = line.strip().split(",")

                if len(data) == 4:
                    students.append({
                        "id": data[0],
                        "name": data[1],
                        "age": data[2],
                        "department": data[3]
                    })

    return students


def save_students(students):
    with open(FILENAME, "w") as file:
        for student in students:
            file.write(
                f"{student['id']},{student['name']},{student['age']},{student['department']}\n"
            )


# ---------------- CRUD FUNCTIONS ---------------- #

def add_student(students):
    print("\n=== Add Student ===")

    sid = input("Student ID: ")

    for student in students:
        if student["id"] == sid:
            print("Student ID already exists!")
            return

    name = input("Name: ")
    age = input("Age: ")
    department = input("Department: ")

    students.append({
        "id": sid,
        "name": name,
        "age": age,
        "department": department
    })

    save_students(students)

    print("Student added successfully.")


def view_students(students):

    if not students:
        print("\nNo student records found.")
        return
    students.sort(key=lambda x: x["id"])
    print("\n-------------------------------")
    print("{:<10} {:<20} {:<8} {:<15}".format(
        "ID", "Name", "Age", "Department"))
    print("-------------------------------")

    for student in students:
        print("{:<10} {:<20} {:<8} {:<15}".format(
            student["id"],
            student["name"],
            student["age"],
            student["department"]
        ))
    print("\nTotal Students:", len(students))


def search_student(students):

    sid = input("\nEnter Student ID: ")

    for student in students:
        if student["id"] == sid:
            print("\nStudent Found")
            print("---------------------")
            print("ID         :", student["id"])
            print("Name       :", student["name"])
            print("Age        :", student["age"])
            print("Department :", student["department"])
            return

    print("Student not found.")

def search_by_name(students):

    name = input("\nEnter Student Name: ").lower()

    found = False

    for student in students:
        if student["name"].lower() == name:
            print("\nStudent Found")
            print("---------------------")
            print("ID         :", student["id"])
            print("Name       :", student["name"])
            print("Age        :", student["age"])
            print("Department :", student["department"])
            found = True

    if not found:
        print("Student not found.")

def update_student(students):

    sid = input("\nEnter Student ID to update: ")

    for student in students:
        if student["id"] == sid:

            print("Leave blank to keep old value.")

            name = input(f"Name ({student['name']}): ")
            age = input(f"Age ({student['age']}): ")
            department = input(f"Department ({student['department']}): ")

            if name:
                student["name"] = name

            if age:
                student["age"] = age

            if department:
                student["department"] = department

            save_students(students)

            print("Student updated successfully.")
            return

    print("Student not found.")


def delete_student(students):

    sid = input("\nEnter Student ID to delete: ")

    for student in students:
        if student["id"] == sid:
            confirm = input("Are you sure you want to delete? (y/n): ")

            if confirm.lower() == "y":
                students.remove(student)
                save_students(students)
                print("Student deleted successfully.")
            else:
                print("Deletion cancelled.")
                return

    print("Student not found.")


# ---------------- MAIN MENU ---------------- #

def main():

    students = load_students()

    while True:

        print("\n==============================")
        print(" STUDENT MANAGEMENT SYSTEM")
        print("==============================")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Search by Name")
        print("5. Update Student")
        print("6. Delete Student")
        print("7. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_student(students)

        elif choice == "2":
            view_students(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            search_by_name(students)

        elif choice == "5":
            update_student(students)

        elif choice == "6":
            delete_student(students)

        elif choice == "7":
            print("\nThank you for using the system.")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()