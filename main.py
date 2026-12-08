import student

def main():
    print("Welcome to Student Management System")
    student.display_students()

    n = 2

    user_in = ""

    while n > 0:
        user_in = int(input(
            "Enter the choice: 1.Add, 2.Display, "
            "3.Search, 4.Delete, 5.Update, 6.Exit: "
        ))

        match user_in:
            case 1:
                student.add_student()

            case 2:
                student.display_students()

            case 3:
                student.search_student()

            case 4:
                student.delete_student()

            case 5:
                student.update_student()

            case 6:
                break

            case _:
                print("Invalid choice")


if __name__ == "__main__":
    main()
