
class ReportsManager:
    def __init__(self, manager):
        self.manager = manager

    def mark_attendance(self):
        if not self.manager.students_info:
            print("Abhi koi student add nahi hua")
            return

        date = self.manager.get_date("Enter date (DD-MM-YYYY): ")

        for info in self.manager.students_info:
            print(f"\n{info['ID']} - {info['Name']}")

            while True:
                status = input("Status [absent/present]: ").strip().lower()

                if status in ["absent", "present"]:
                    break

                print("Ghalat status hai")

            records = info.setdefault("Attendance", [])

            for record in records:
                if record["Date"] == date:
                    record["Status"] = status
                    print("Existing attendance updated!")
                    break
            else:
                records.append({
                    "Date": date,
                    "Status": status
                })

        self.manager.save_info()
        print("Attendance marked successfully!")

    def view_attendance_history(self):
        student_id = self.manager.get_id("Enter student ID: ")
        info = self.manager.find_student(student_id)

        if not info:
            print("Student nahi mila")
            return

        records = info.get("Attendance", [])

        if not records:
            print("Is student ki attendance abhi mark nahi hui")
            return

        print("\n========== ATTENDANCE HISTORY ==========")
        self.manager.show_student(info)

        print("\nDate          Status")
        print("---------------------------")

        for record in records:
            print(f"{record['Date']}    {record['Status']}")

        print("---------------------------")

        present = sum(
            record["Status"] == "present" for record in records
        )

        print(f"Total Days: {len(records)}")
        print(f"Present: {present}")
        print(f"Absent: {len(records) - present}")

    def daily_reports(self):
        if not self.manager.students_info:
            print("Abhi koi student add nahi hua")
            return

        date = self.manager.get_date("Enter date (DD-MM-YYYY): ")

        present = 0
        absent = 0

        print(f"\nDaily Report: {date}")
        print(f"{'ID':<10}{'Name':<20}Status")
        print("-" * 40)

        for info in self.manager.students_info:
            status = "not marked"

            for record in info.get("Attendance", []):
                if record["Date"] == date:
                    status = record["Status"]
                    break

            if status == "present":
                present += 1
            elif status == "absent":
                absent += 1

            print(f"{info['ID']:<10}{info['Name']:<20}{status}")

        print("-" * 40)

        total_marked = present + absent

        print(f"Total Students: {len(self.manager.students_info)}")
        print(f"Present: {present}")
        print(f"Absent: {absent}")
        print(f"Not Marked: {len(self.manager.students_info) - total_marked}")

        if total_marked > 0:
            rate = (present / total_marked) * 100
            print(f"Attendance Rate: {rate:.2f}%")
        else:
            print("Attendance Rate: Calculate nahi ho sakti")

    def attendance_percentage(self):
        student_id = self.manager.get_id("Enter student ID: ")
        info = self.manager.find_student(student_id)

        if not info:
            print("Student nahi mila")
            return

        records = info.get("Attendance", [])

        if not records:
            print("Is student ki attendance abhi mark nahi hui")
            return

        present = sum(
            record["Status"] == "present" for record in records
        )

        total = len(records)
        absent = total - present
        percentage = (present / total) * 100

        print(f"\nStudent Name: {info['Name']}")
        print(f"Total Days: {total}")
        print(f"Present: {present}")
        print(f"Absent: {absent}")
        print(f"Percentage: {percentage:.2f}%")
