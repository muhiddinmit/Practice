''''
Array & set 
(1) array 
(2) set
(3) special operators with set
'''

print("===== Array =====")

from array import array
numbers = array("I", [1, 2, 4, 6, 8, 2, 1,9])
print("numbers", numbers)

print('------------')

numbers.append(100)
print(f"numbers (1) :{numbers}")
print("-------")


numbers.insert(0,14)
print(f"numbers(2) : {numbers}")

numbers.remove(2)
numbers.pop()
print(f"numbers(3) : {numbers}")

print("---------------------")

del numbers[1:3]
print(f"numbers(4): {numbers}")