"""'
Array & set
(1) array
(2) set
(3) special operators with set
"""

print("===== Array =====")

from array import array

numbers = array("I", [1, 2, 4, 6, 8, 2, 1, 9])
print("numbers", numbers)

print("------------")

numbers.append(100)
print(f"numbers (1) :{numbers}")
print("-------")


numbers.insert(0, 14)
print(f"numbers(2) : {numbers}")

numbers.remove(2)
numbers.pop()
print(f"numbers(3) : {numbers}")

print("---------------------")

del numbers[1:3]
print(f"numbers(4): {numbers}")


print("====== set ==========")
# {set} is unique collection of without keeping order , set does not allow duplicates
new_numbers = set(numbers)
print(f" {new_numbers} and its type is {type(new_numbers)}")


print("--------------")
new_numbers.add(100)
print(f" new_numbers (1) : {new_numbers}")

new_numbers.add(200)
print(f"new_numbers (2) :{new_numbers}")

print(f" (1) {hash(100)}, (2) {hash(200)}")

print("====== specific operators with set =======")
# | , & , -
a = {10, 20, 30, 40}
b = {20, 30, 40}
a - b  # difference
a | b  # union
a & b  # intersection
print(a - b)
print(a | b)
print(a & b)

a = 5
b = 10
c = a * b

print(a + b)
