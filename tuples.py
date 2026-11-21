"""
tuples
(1) tuple vs list
(2) unpacking arguments
(3) Zip

"""

print("==== Tuple vs List =======")


# literal
number =[10,20,30,40]
print(f" the type of number is {type(number)}")

# constructor

print('----------------')

message = list("Hello world! ")
print(f" type of message {type(message)}, and this is like: {message}")

fruits = ["Apple","Banana","Kiwi", "Orange"]
print(f"the fruits {fruits}")

# changing elements in list
print("---------")

fruits[2] = "Melon"
print(fruits)

fruits[0] = "None"
print(f"after some changing the result is {fruits}")

del(fruits[1])
print(fruits)

# we cannot mutate tuples
print("--------------------------")
animals = ('dog', 'cat', 'fish')
mixed_obj = (10, "Mit", True, None)

print ("The animals is ", type(animals))
print(animals[2])

print(f"the type of mixed_obj is {type(mixed_obj)}, and {mixed_obj}")

animals[0]="bird"