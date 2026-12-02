"""
storage.py
Covers Unit 2 (Sets, Dicts, Comprehensions, Coding Patterns) & Unit 3 (CSV/JSON File I/O, Generators, Lambdas).
"""

import csv
import json
from models import UGStudent, PGStudent, Student, InvalidStudentDataError, StudentNotFoundError


def create_student_object(row: dict) -> Student:
    """Factory helper returning UGStudent or PGStudent based on program."""
    marks = {
        "Web_Dev": int(row["Web_Dev"]),
        "Python": int(row["Python"]),
        "Maths_and_Stats": int(row["Maths_and_Stats"]),
        "CS": int(row["CS"]),
        "Data_Science": int(row["Data_Science"]),
    }
    program = row["program"].strip().upper()
    if program == "PG":
        return PGStudent(row["student_id"], row["name"], program, float(row["attendance"]), marks)
    return UGStudent(row["student_id"], row["name"], program, float(row["attendance"]), marks)


def load_students_from_csv(filepath: str = "students_data.csv") -> list:
    """Reads CSV records, removes duplicate IDs using a Set, and returns Student objects."""
    students = []
    seen_ids = set()  # Unit 2: Set for duplicate detection pattern

    with open(filepath, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            sid = row["student_id"].strip().upper()
            if sid in seen_ids:
                continue
            seen_ids.add(sid)
            students.append(create_student_object(row))
    return students


def save_students_to_csv(students: list, filepath: str = "students_data.csv") -> None:
    """Writes all student records back to CSV."""
    if not students:
        return
    fieldnames = list(students[0].to_dict().keys())
    with open(filepath, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for student in students:
            writer.writerow(student.to_dict())


def export_summary_to_json(students: list, filepath: str = "students_summary.json") -> None:
    """Exports structured student summaries with computed grades to JSON."""
    payload = [
        {**s.to_dict(), "Computed_Grade": s.compute_grade(), "At_Risk": s.is_at_risk()}
        for s in students  # Unit 2: List comprehension
    ]
    with open(filepath, mode="w", encoding="utf-8") as file:
        json.dump(payload, file, indent=4)


def student_stream(students: list):
    """Unit 3: Generator yielding one student record at a time."""
    for student in students:
        yield student


def get_grade_frequency(students: list) -> dict:
    """Unit 2: Frequency counting pattern using a dictionary."""
    freq = {}
    for s in students:
        grade = s.compute_grade()
        freq[grade] = freq.get(grade, 0) + 1
    return freq


def search_student_by_id(students: list, student_id: str) -> Student:
    """Linear search raising a custom exception if not found."""
    target = student_id.strip().upper()
    for s in student_stream(students):
        if s.student_id == target:
            return s
    raise StudentNotFoundError(f"No student record found with ID '{target}'.")


def sort_students(students: list, by: str = "percentage", descending: bool = True) -> list:
    """Unit 3: Sorting using lambda expressions as sort keys."""
    key_map = {
        "percentage": lambda s: s.percentage(),
        "attendance": lambda s: s.attendance,
        "name": lambda s: s.name,
    }
    sort_fn = key_map.get(by, key_map["percentage"])
    return sorted(students, key=sort_fn, reverse=descending)