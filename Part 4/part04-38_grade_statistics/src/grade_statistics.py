# Write your solution here
import math

def main():
    number_list = inputs_from_user()
    analyze(number_list)

def inputs_from_user():
    number_list = []
    while(True):
        numbers = input("Exam points and exercises completed: ")
        if(numbers == ""):
            break
        new_list = numbers.split(" ", 1)
        for item in new_list:
            number_list.append(int(item))
    return number_list

def analyze(numbers: list[int]):
    passing_grades = 0
    exam_points = []
    exercises_completed = []
    exercise_points = []
    grades = []
    grades_0 = 0
    grades_1 = 0
    grades_2 = 0
    grades_3 = 0
    grades_4 = 0
    grades_5 = 0
    points_pre_grade = []
    for i in range(len(numbers)):
        if i%2 == 0:
            exam_points.append(numbers[i])
        else:
            exercises_completed.append(numbers[i])
    for i in range(len(exercises_completed)):
        exercise_points.append(math.floor(exercises_completed[i] * 0.1))
    for i in range(len(exam_points)):
        points_pre_grade.append(exam_points[i] + exercise_points[i])
    for i in range(len(points_pre_grade)):
        if points_pre_grade[i] < 15 or exam_points[i] < 10:
            grades.append(0)
            grades_0 += 1
        elif points_pre_grade[i] < 18:
            grades.append(1)
            grades_1 += 1
        elif points_pre_grade[i] < 21:
            grades.append(2)
            grades_2 += 1
        elif points_pre_grade[i] < 24:
            grades.append(3)
            grades_3 += 1
        elif points_pre_grade[i] < 28:
            grades.append(4)
            grades_4 += 1
        else:
            grades.append(5)
            grades_5 += 1
    #points_avg = sum(exam_points)/len(exam_points)
    points_avg = sum(points_pre_grade)/len(points_pre_grade)
    passing_grades = grades_1 + grades_2 + grades_3 + grades_4 + grades_5
    passing_grades_avg = passing_grades/len(grades)*100
    print("Statistics:")
    print(f"Points average: {points_avg:.1f}")
    print(f"Pass percentage: {passing_grades_avg:.1f}")
    print("Grade distribution:")
    print(" 5: "+ "*" * grades_5)
    print(" 4: "+ "*" * grades_4)
    print(" 3: "+ "*" * grades_3)
    print(" 2: "+ "*" * grades_2)
    print(" 1: "+ "*" * grades_1)
    print(" 0: "+ "*" * grades_0)

main()