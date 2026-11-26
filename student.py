# def create_student(name, usn, college, city):
#     return {
#         "name": name,
#         "usn": usn,
#         "college": college,
#         "city": city,
#     }


# if __name__ == "__main__":
#     name = input("Student name: ")
#     usn = input("USN: ")
#     college = input("College name: ")
#     city = input("City: ")

#     student = create_student(name, usn, college, city)
#     print("\n--- Student Details ---")
#     print("Name:", student["name"])
#     print("USN:", student["usn"])
#     print("College:", student["college"])
#     print("City:", student["city"])

def create_student(name, usn, college, city, email):
    return {
        "name": name,
        "usn": usn,
        "college": college,
        "city": city,
        "email": email,
    }


if __name__ == "__main__":
    name = input("Student name: ")
    usn = input("USN: ")
    college = input("College name: ")
    city = input("City: ")
    email = input("Email ID: ")

    student = create_student(name, usn, college, city, email)
    print("\n--- Student Details ---")
    print("Name:", student["name"])
    print("USN:", student["usn"])
    print("College:", student["college"])
    print("City:", student["city"])
    print("Email:", student["email"])