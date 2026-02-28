#STUDENT_GRADE_MANAGER

Students = [
    {"name":"Ali",    "MS":67,  "ES":76, "SS":87},
    {"name":"Hammad", "MS":51,  "ES":76, "SS":97},
    {"name":"Usman",  "MS":100, "ES":81, "SS":87},
    {"name":"Malka",  "MS":87,  "ES":86, "SS":81}
]

highest = 0
name_of_topper = ""

print("======= Student Grade Report =======\n")

for student in Students:
    average = (student["MS"] + student["ES"] + student["SS"]) / 3

    if average >= 80:
        grade = "A "
    elif average >= 70:
        grade = "B "
    elif average >= 60:
        grade = "C "
    elif average >= 50:
        grade = "D "
    else:
        grade = "F "

    if average > highest:
        highest = average
        name_of_topper = student["name"]

    print(f"Student : {student['name']}")
    print(f"Scores  : Math={student['MS']} English={student['ES']} Science={student['SS']}")
    print(f"Average : {average:.2f}")
    print(f"Grade   : {grade}")
    print("-" * 38)

print(f"\n TOPPER: {name_of_topper} with {highest:.2f} average!")
