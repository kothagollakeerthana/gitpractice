
from app.student import Student


def test_student_details():
    student = Student(
        name="Keerthana",
        age=23,
        course="Python"
    )

    assert student.get_details() == (
        "Name: Keerthana, Age: 23, Course: Python"
        "Name: jhansi, Age: 23, Course: Python"
    )