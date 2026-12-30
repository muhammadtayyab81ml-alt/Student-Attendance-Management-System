from datetime import datetime
import json


class StudentManager:
    def __init__(self):
        self.students_info = []
        self.classes = ["1st", "2nd", "3rd", "4th", "5th", "6th",
                        "7th", "8th", "9th", "10th", "11th", "12th"]
        self.load_info()

    def load_info(self):
        try:
            with open("students.json", "r") as file:
                self.students_info = json.load(file)

        except FileNotFoundError:
            self.students_info = []

        except json.JSONDecodeError:
            print("students.json khali ya kharab hai")
            raise

    def save_info(self):
        with open("students.json", "w") as file:
            json.dump(self.students_info, file, indent=4)

    def get_id(self, prompt):
        while True:
            student_id = input(prompt).strip().upper()
            if not student_id:
                print("ID khali nahi ho sakti")
            elif student_id.startswith("S") and student_id[1:].isdecimal():
                return student_id
            else:
                print("Ghalat! ID aise likhein: S101")

    def get_name(self, prompt):
        while True:
            name = input(prompt).strip()
            if not name:
                print("Name khali nahi ho sakta")
            elif name.replace(" ", "").isalpha():
                return name
            else:
                print("Name mein sirf letter likhein")

    def get_class(self, prompt):
        while True:
            student_class = input(prompt).strip().lower()
            if not student_class:
                print("Class khali nahi ho sakti")
            elif student_class in self.classes:
                return student_class
            else:
                print("Ghalat! Class aise likhein: 9th")

    def get_roll(self, prompt):
        while True:
            roll_num = input(prompt).strip()
            if not roll_num:
                print("Roll number khali nahi ho sakta")
            elif roll_num.isdecimal():
                return roll_num
            else:
                print("Roll number mein sirf digits likhein")

    def get_date(self, prompt):
        while True:
            date = input(prompt).strip()
            if not date:
                print("Date khali nahi ho sakti")
                continue

            try:
                return datetime.strptime(date, "%d-%m-%Y").strftime("%d-%m-%Y")
            except ValueError:
                print("Invalid date. Use DD-MM-YYYY (e.g. 25-12-2026).")

    def find_student(self, student_id):
        for info in self.students_info:
            if info["ID"] == student_id:
                return info
        return None

    def show_student(self, info):
        print(f"ID: {info['ID']}")
        print(f"Name: {info['Name']}")
        print(f"Class: {info['Class']}")
        print(f"Roll number: {info['Roll number']}")

    def add_student(self):
        while True:
            student_id = self.get_id("Enter student ID: ")
            if not self.find_student(student_id):
                break
            print("Ye ID pehle se mojood hai")

        name = self.get_name("Enter name: ")
        student_class = self.get_class("Enter class: ")
        roll_num = self.get_roll("Enter roll number: ")

        self.students_info.append({
            "ID": student_id,
            "Name": name,
            "Class": student_class,
            "Roll number": roll_num,
            "Attendance": []
        })
        self.save_info()
        print("Student information added successfully!")

    def view_students(self):
        if not self.students_info:
            print("Koi student mojud nahi hai")
            return

        for number, info in enumerate(self.students_info, start=1):
            print(f"\n# {number}")
            self.show_student(info)

    def search_student(self):
        info = self.find_student(self.get_id("Enter student ID: "))
        if info:
            self.show_student(info)
        else:
            print("Student nahi mila")

    def update_student(self):
        info = self.find_student(self.get_id("Enter student ID: "))
        if not info:
            print("Student nahi mila")
            return

        self.show_student(info)
        print("\nNayi details likhein:")
        info["Name"] = self.get_name("Enter name: ")
        info["Class"] = self.get_class("Enter class: ")
        info["Roll number"] = self.get_roll("Enter roll number: ")
        self.save_info()
        print("Student update ho gaya!")

    def delete_student(self):
        info = self.find_student(self.get_id("Enter student ID: "))
        if not info:
            print("Student nahi mila")
            return

        self.show_student(info)
        answer = input("Kya waqai delete karna hai? (y/n): ").strip().lower()
        if answer == "y":
            self.students_info.remove(info)
            self.save_info()
            print("Student delete ho gaya!")
        else:
            print("Delete cancel ho gaya")