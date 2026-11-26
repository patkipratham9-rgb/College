def create_student(name, usn, college, city):
    return {
        "name": name,
        "usn": usn,
        "college": college,
        "city": city,
    }


if __name__ == "__main__":
    name = input("Student name: ")
    usn = input("USN: ")
    college = input("College name: ")
    city = input("City: ")

    student = create_student(name, usn, college, city)
    print("\n--- Student Details ---")
    print("Name:", student["name"])
    print("USN:", student["usn"])
    print("College:", student["college"])
    print("City:", student["city"])