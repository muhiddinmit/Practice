"""
Packages & debugging :

(1) Python packages and Core package
(2) Package manager & External packages
(3) Debugging

"""

print("====  (1) Python packages and Core package ======= ")
""" Python packages/modules : core, file and external """

""" import turtle

# core package
t = turtle.Turtle()
t.shape("turtle")
t.speed(2)
t.circle(120)


turtle.done  """

print("-----------------------------------")
my_file = open("Folder/message.txt", "r")

try:
    content = my_file.read()
    print("content:", content)

finally:
    my_file.close()

# with context

with open("Folder/message.txt", "r") as your_file:
    content = your_file.read()
    print("content", content)

print("Done")


print("=========== (3) Debugging ===========")


def get_summary(*args):
    total_amount = 10
    for x in args:
        total_amount += x
    return total_amount


test = 100
numbers = get_summary(1, 3, 4, 5, 10)  # call
print(numbers)
