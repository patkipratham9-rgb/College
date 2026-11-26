# from student import create_student


# def test_student_details():
#     s = create_student("Pratham Patki", "01FE25BCA104", "KLE Technological University", "Hubballi")
#     assert s["name"] == "Pratham Patki"
#     assert s["usn"] == "01FE25BCA104"
#     assert s["college"] == "KLE Technological University"
#     assert s["city"] == "Hubballi"

from student import create_student


def test_student_details():
    s = create_student(
        "Pratham Patki",
        "01FE25BCA173",
        "KLE Technological University",
        "Hubballi",
        "pratham@example.com",
    )
    assert s["name"] == "Pratham Patki"
    assert s["usn"] == "01FE25BCA173"
    assert s["college"] == "KLE Technological University"
    assert s["city"] == "Hubballi"
    assert s["email"] == "pratham@example.com"