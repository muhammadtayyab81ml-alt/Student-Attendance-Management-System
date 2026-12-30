from attendance_manager import StudentManager
from reports import ReportsManager

manager = StudentManager()
reports = ReportsManager(manager)


def show_menu():
    print("\n========== STUDENT ATTENDANCE MANAGEMENT SYSTEM ==========")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Mark Attendance")
    print("7. Attendance History")
    print("8. Daily Report")
    print("9. Attendance Percentage")
    print("10. Exit")


def main():
    while True:
        show_menu()

        choice = input("\nEnter your choice (1-10): ").strip()

        if choice == "1":
            manager.add_student()

        elif choice == "2":
            manager.view_students()

        elif choice == "3":
            manager.search_student()

        elif choice == "4":
            manager.update_student()

        elif choice == "5":
            manager.delete_student()

        elif choice == "6":
            reports.mark_attendance()

        elif choice == "7":
            reports.view_attendance_history()

        elif choice == "8":
            reports.daily_reports()

        elif choice == "9":
            reports.attendance_percentage()

        elif choice == "10":
            print("Program successfully closed!")
            break

        else:
            print("Invalid choice! Please enter 1 to 10.")


if __name__ == "__main__":
    main()