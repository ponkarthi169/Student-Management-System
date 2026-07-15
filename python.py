# Student Management System

students = []

while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        name = input("Enter Student Name: ")
        roll = input("Enter Roll Number: ")

        mark1 = int(input("Enter Mark 1: "))
        mark2 = int(input("Enter Mark 2: "))
        mark3 = int(input("Enter Mark 3: "))

        total = mark1 + mark2 + mark3
        average = total / 3

        if average >= 90:
            grade = "A"
        elif average >= 75:
            grade = "B"
        elif average >= 50:
            grade = "C"
        else:
            grade = "Fail"

        student = {
            "Name": name,
            "Roll": roll,
            "Total": total,
            "Average": average,
            "Grade": grade
        }

        students.append(student)
        print("Student added successfully!")

    elif choice == "2":
        if len(students) == 0:
            print("No student records found.")
        else:
            print("\n----- Student Records -----")
            for s in students:
                print("--------------------------")
                print("Name    :", s["Name"])
                print("Roll No :", s["Roll"])
                print("Total   :", s["Total"])
                print("Average :", round(s["Average"], 2))
                print("Grade   :", s["Grade"])

    elif choice == "3":
        roll = input("Enter Roll Number to Search: ")
        found = False

        for s in students:
            if s["Roll"] == roll:
                print("\nStudent Found")
                print("Name    :", s["Name"])
                print("Roll No :", s["Roll"])
                print("Total   :", s["Total"])
                print("Average :", round(s["Average"], 2))
                print("Grade   :", s["Grade"])
                found = True
                break

        if not found:
            print("Student not found.")

    elif choice == "4":
        print("Thank you for using the Student Management System!")
        break

    else:
        print("Invalid choice! Please try again.")
