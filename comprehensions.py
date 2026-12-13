"""
Comprehension

(1) What is comprrehension & list comp
(2) set and dictionary comprehension

"""

print("======== Whats comprehension and list comp ====")

# comprehension acts like spread operator
"""
comprehension genral syntax :
(1) *iterable
(2) <expresioon> for item in iterable
(3) <expression for item in iterable <condition>

"""

# list comp.
numbers = [1, 3, 4, 3, 5, 8, 10]

new_numbers = [*numbers]
print("new_numbers", new_numbers)  # a version

print(numbers is new_numbers)
print("--------------")

print(id(numbers), id(new_numbers))


print("---------------------")
people = [("John", 20), ("Albert", 30), ("Jackson", 25), ("Ali", 35)]
list_people = [person[0] for person in people]  # b version
print("list_people", list_people)

people_age = [person[0] for person in people if person[1] > 25]
print("-------------------")
print("people_age", people_age)  # version c


print("========== set & dictionary comp =========")
set_numbs = {*numbers}  # a version
print("set_numbs", set_numbs)

print("------------------")

dict_people = {person[0]: person[1] for person in people}  # version b
print("dict_people", dict_people)

print("------------------")

dic_people = {person[0]: person[1] for person in people if person[1] > 30}
print("dic_people", dic_people)


# problem set

print("-----------------")
students = [
    {"name": "Ali", "score": 85},
    {"name": "Vali", "score": 45},
    {"name": "Hasan", "score": 92},
    {"name": "John", "score": 65},
    {"name": "Ali", "score": 85},
    {"name": "Sarah", "score": 38},
    {"name": "David", "score": 76},
    {"name": "Mike", "score": 55},
]

# 1
print("-------------- 1 ------------------")
list_students = [student["name"] for student in students if student["score"] >= 70]
print("list_studetn", list_students)

# 2
print("-------- 2-----------------")
uniq_student = {student["name"] for student in students}
print(uniq_student)

# 3
print("-----------  3 ------------")

dict_student = {
    student["name"]: student["score"] for student in students if student["score"] > 50
}
print(dict_student)
