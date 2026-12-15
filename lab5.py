from functools import reduce
from typing import Optional


STUDENTS = (
    {"name": "Анна", "age": 20, "grade": 4.5},
    {"name": "Борис", "age": 22, "grade": 3.8},
    {"name": "Виктор", "age": 19, "grade": 4.2},
    {"name": "Галина", "age": 21, "grade": 4.9},
    {"name": "Дмитрий", "age": 23, "grade": 3.5},
)


# Уровень 1
format_students = lambda students: map(
    lambda student: f"Имя: {student['name']}, Оценка: {student['grade']}",
    students
)

STUDENT_LINES = lambda: list(format_students(STUDENTS))


# Уровень 2
high_grades = lambda students: filter(
    lambda student: student["grade"] > 4.0,
    students
)

SELECTED_STUDENTS = lambda: list(high_grades(STUDENTS))


# Уровень 3
def mean(total: int, count: int) -> Optional[float]:
    return total / count if count else None


def average_age(students) -> Optional[float]:
    return mean(*reduce(
        lambda stats, student: (stats[0] + student["age"], stats[1] + 1),
        students,
        (0, 0)
    ))


AVERAGE_AGE = lambda: average_age(high_grades(STUDENTS))
