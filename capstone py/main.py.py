"""
main.py
Covers Unit 1: Menu-driven while loop, if-elif-else branching, break/continue,
input validation with type casting, and f-string formatted tables.
"""

from models import SUBJECTS, InvalidStudentDataError, StudentNotFoundError
from storage import (
    load_students_from_csv,
    save_students_to_csv,
    export_summary_to_json,
    create_student_object,
    search_student_by_id,
    sort_students,
    get_grade_frequency,
)
from analysis import run_full_analytics


def get_valid_float(prompt: str, min_val: float = 0.0, max_val: float = 100.0) -> float:
    """Helper for validated numeric input with type casting."""
    while True:
        try:
            val = float(input(prompt))
            if min_val <= val <= max_val:
                return val
            print(f"Value must be between {min_val} and {max_val}.")
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def add_new_student(students: list) -> None:
    """Collects validated inputs to add a new UG or PG student."""
    sid = input("Enter Student ID (e.g., STU1076): ").strip().upper()
    if any(s.student_id == sid for s in students):
        print(f"Error: Student ID {sid} already exists.")
        return

    name = input("Enter Student Name: ").strip()
    program = input("Enter Program (UG/PG): ").strip().upper()
    if program not in ("UG", "PG"):
        print("Invalid program. Defaulting to UG.")
        program = "UG"

    attendance = get_valid_float("Enter Attendance % (0-100): ")
    marks = {}
    for sub in SUBJECTS:
        marks[sub] = int(get_valid_float(f"Enter marks for {sub} (0-100): "))

    try:
        new_student = create_student_object({
            "student_id": sid,
            "name": name,
            "program": program,
            "attendance": attendance,
            **marks,
        })
        students.append(new_student)
        save_students_to_csv(students)
        print(f"Added {new_student.name} ({new_student.student_id}) successfully!")
    except InvalidStudentDataError as e:
        print(f"Validation Error: {e}")


def main():
    students = load_students_from_csv("students_data.csv")
    print(f"Loaded {len(students)} student records from students_data.csv.")

    while True:
        print("\n" + "=" * 52)
        print("  STUDENT GRADE & PERFORMANCE ANALYTICS SYSTEM")
        print("=" * 52)
        print("1. View Top 10 Students (Sorted by Percentage)")
        print("2. Search Student by ID")
        print("3. Add New Student Record")
        print("4. View Grade Frequency & At-Risk Students")
        print("5. Run Pandas/NumPy Analytics & Generate Charts")
        print("6. Export Summary to JSON")
        print("7. Exit")

        choice = input("\nSelect an option (1-7): ").strip()

        if choice == "1":
            ranked = sort_students(students, by="percentage", descending=True)[:10]
            print("\n--- TOP 10 STUDENTS ---")
            for idx, s in enumerate(ranked, start=1):
                print(f"{idx:>2}. {s}")

        elif choice == "2":
            sid = input("Enter Student ID to search: ")
            try:
                student = search_student_by_id(students, sid)
                print("\nRecord Found:")
                print(student)
                print("Subject Marks:", student.get_flat_marks())
            except StudentNotFoundError as e:
                print(f"Search Error: {e}")

        elif choice == "3":
            add_new_student(students)

        elif choice == "4":
            freq = get_grade_frequency(students)
            print("\n--- GRADE DISTRIBUTION (ALL STUDENTS) ---")
            for grade, count in sorted(freq.items()):
                print(f"Grade {grade:<16}: {count} students")

            # List comprehension for at-risk filtering (Unit 2)
            at_risk_list = [s for s in students if s.is_at_risk()]
            print(f"\nTotal At-Risk Students (Attendance < 75% or Fail): {len(at_risk_list)}")
            for s in at_risk_list[:10]:
                print(" ->", s)

        elif choice == "5":
            save_students_to_csv(students)
            run_full_analytics("students_data.csv")

        elif choice == "6":
            export_summary_to_json(students, "students_summary.json")
            print("Exported full student analytics to students_summary.json.")

        elif choice == "7":
            print("Exiting Student Analytics System. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 7.")
            continue


if __name__ == "__main__":
    main()