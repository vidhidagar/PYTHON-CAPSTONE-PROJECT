"""
models.py
Covers Unit 2 (Recursion, Tuples, Dicts) & Unit 3 (OOP, Encapsulation, Inheritance, Polymorphism, Custom Exceptions).
"""

# Immutable tuple of core subjects (Unit 2: Tuple)
SUBJECTS = ("Web_Dev", "Python", "Maths_and_Stats", "CS", "Data_Science")


class InvalidStudentDataError(Exception):
    """Custom exception raised when student marks or attendance are out of valid bounds."""
    pass


class StudentNotFoundError(Exception):
    """Custom exception raised when a searched Student ID does not exist."""
    pass


def recursive_average(nested_marks):
    """
    Unit 2: Recursive function to compute average marks from nested structures
    (supports dicts, lists, or tuples of numbers).
    """
    def _flatten(data):
        if isinstance(data, dict):
            values = list(data.values())
            return _flatten(values) if values else []
        if isinstance(data, (list, tuple)):
            if not data:
                return []
            return _flatten(data[0]) + _flatten(data[1:])
        if isinstance(data, (int, float)):
            return [float(data)]
        return []

    flat_scores = _flatten(nested_marks)
    return round(sum(flat_scores) / len(flat_scores), 2) if flat_scores else 0.0


class Student:
    """Base class demonstrating encapsulation and common student attributes."""

    def __init__(self, student_id: str, name: str, program: str, attendance: float, marks: dict):
        if not (0.0 <= attendance <= 100.0):
            raise InvalidStudentDataError(f"Attendance {attendance}% must be between 0 and 100.")
        for subj, score in marks.items():
            if not (0 <= score <= 100):
                raise InvalidStudentDataError(f"Invalid score {score} in {subj}. Must be 0-100.")

        # Encapsulated attributes (Unit 3)
        self.__student_id = student_id.strip().upper()
        self.__name = name.strip().title()
        self.__program = program.strip().upper()
        self.__attendance = float(attendance)
        # Nested structure demonstrating Unit 2 & recursive averaging
        self.__marks = {
            "Core_Computing": {
                "Web_Dev": int(marks["Web_Dev"]),
                "Python": int(marks["Python"]),
                "CS": int(marks["CS"]),
            },
            "Analytical": {
                "Maths_and_Stats": int(marks["Maths_and_Stats"]),
                "Data_Science": int(marks["Data_Science"]),
            },
        }

    # Getters (Encapsulation)
    @property
    def student_id(self) -> str:
        return self.__student_id

    @property
    def name(self) -> str:
        return self.__name

    @property
    def program(self) -> str:
        return self.__program

    @property
    def attendance(self) -> float:
        return self.__attendance

    @property
    def nested_marks(self) -> dict:
        return self.__marks

    def get_flat_marks(self) -> dict:
        """Flattens nested marks dictionary into a single-level dictionary."""
        flat = {}
        for category in self.__marks.values():
            flat.update(category)
        return flat

    def total_obtained(self) -> int:
        return sum(self.get_flat_marks().values())

    def percentage(self) -> float:
        """Uses the recursive_average function on nested marks."""
        return recursive_average(self.__marks)

    def compute_grade(self) -> str:
        """Base grading scheme (overridden by subclasses)."""
        pct = self.percentage()
        if pct >= 80:
            return "A"
        elif pct >= 65:
            return "B"
        elif pct >= 50:
            return "C"
        elif pct >= 40:
            return "D"
        return "F"

    def is_at_risk(self) -> bool:
        """Identifies students with low attendance (<75%) or failing grade."""
        return self.__attendance < 75.0 or self.compute_grade() == "F"

    def to_dict(self) -> dict:
        """Serializes student object to a flat dictionary for CSV/JSON export."""
        flat = self.get_flat_marks()
        return {
            "student_id": self.__student_id,
            "name": self.__name,
            "program": self.__program,
            "attendance": self.__attendance,
            "Web_Dev": flat["Web_Dev"],
            "Python": flat["Python"],
            "Maths_and_Stats": flat["Maths_and_Stats"],
            "CS": flat["CS"],
            "Data_Science": flat["Data_Science"],
            "Max_Marks_Per_Subject": 100,
            "Total_Obtained": self.total_obtained(),
            "Total_Max": 500,
            "Percentage": self.percentage(),
        }

    def __str__(self) -> str:
        return (
            f"{self.__student_id:<8} | {self.__name:<12} | {self.__program:<3} | "
            f"Att: {self.__attendance:>5.1f}% | Pct: {self.percentage():>5.2f}% | "
            f"Grade: {self.compute_grade()}"
        )


class UGStudent(Student):
    """Undergraduate student with standard passing threshold (40%)."""

    def compute_grade(self) -> str:
        pct = self.percentage()
        if pct >= 85:
            return "O (Outstanding)"
        elif pct >= 70:
            return "A"
        elif pct >= 55:
            return "B"
        elif pct >= 40:
            return "C"
        return "F"


class PGStudent(Student):
    """Postgraduate student with stricter grading standards (50% minimum pass)."""

    def compute_grade(self) -> str:
        pct = self.percentage()
        if pct >= 85:
            return "O (Distinction)"
        elif pct >= 75:
            return "A"
        elif pct >= 60:
            return "B"
        elif pct >= 50:
            return "C"
        return "F"