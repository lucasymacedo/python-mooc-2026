# Write your solution here
def add_student(students : dict, name : str):
    courses = []
    students[name] = courses
def print_student(students : dict, name : str):    
    if name in students.keys():
        grade = 0
        if len(students[name]) > 0:
            print(f"{name}:\n {len(students[name])} completed courses:")
        else:
            print(f"{name}:\n no completed courses")
        for i in range(len(students[name])):
            grade += students[name][i][1]
            print(f"  {students[name][i][0]} {students[name][i][1]}")
        if len(students[name]) != 0:
            print(f" average grade {grade/len(students[name])}")
    else:
        print(f"{name}: no such person in the database")


def add_course(students : dict, name : str, course_grade : tuple):
    if course_grade[1] != 0:
        if name in students:

            found = False
            for i in range(len(students[name])):
                course = students[name][i][0]
                grade = students[name][i][1]

                if course == course_grade[0]:
                    found = True
                    if course_grade[1] > grade:
                        students[name][i] = course_grade
                    break
            if not found:
                students[name].append(course_grade)


def summary(students : dict):
    most_completed_name = ""
    most_completed_courses = 0
    total = 0
    avg = 0.0
    best_avg_grade = 0.0
    best_avg_name = ""
    for name in students.keys():
        total = 0
        avg = 0.0
        if most_completed_courses < len(students[name]):
            most_completed_courses = len(students[name])
            most_completed_name = name
        if len(students[name]) > 0:
            for course, grade in students[name]:
                total += grade
            avg = total/len(students[name])
            if best_avg_grade < avg:
                best_avg_grade = avg
                best_avg_name = name
    print(f"students {len(students.keys())}")
    print(f"most courses completed {most_completed_courses} {most_completed_name}")
    print(f"best average grade {best_avg_grade} {best_avg_name}")

if __name__ == "__main__":
    students = {}
    add_student(students, "Peter")
    add_student(students, "Eliza")
    add_course(students, "Peter", ("Data Structures and Algorithms", 1))
    add_course(students, "Peter", ("Introduction to Programming", 1))
    add_course(students, "Peter", ("Advanced Course in Programming", 1))
    add_course(students, "Eliza", ("Introduction to Programming", 5))
    add_course(students, "Eliza", ("Introduction to Computer Science", 4))
    summary(students)