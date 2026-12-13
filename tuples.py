"""
tuples
(1) tuple vs list
(2) unpacking arguments
(3) Zip

"""

print("==== Tuple vs List =======")


# literal
number = [10, 20, 30, 40]
print(f" the type of number is {type(number)}")

# constructor

print("----------------")

message = list("Hello world! ")
print(f" type of message {type(message)}, and this is like: {message}")

fruits = ["Apple", "Banana", "Kiwi", "Orange"]
print(f"the fruits {fruits}")

# changing elements in list
print("---------")

fruits[2] = "Melon"
print(fruits)

fruits[0] = "None"
print(f"after some changing the result is {fruits}")

del fruits[1]
print(fruits)

# we cannot mutate tuples
print("--------------------------")
animals = ("dog", "cat", "fish")
mixed_obj = (10, "Mit", True, None)

print("The animals is ", type(animals))
print(animals[2])

print(f"the type of mixed_obj is {type(mixed_obj)}, and {mixed_obj}")


# this below gives error because as we said above tuple is immutable!!!
# animals[0]="bird"
# print (animals)

print("====== Unpacking arguments =======")

groups = ["MIT", "Devex", "Stanford", "Harvard"]

x, y, *z = groups
print(f" the x is {x}, the y is {y}")
print("z is ", z)  # list

# args --> tuple


def calculate(*args):
    print(f"The args {args}")
    total = 1

    for x in args:
        total *= x

    print(f" the last total {total}")
    return total


# call

calculate(5, 4, 10)
calculate(10, 2)

print("-----------")
# **kwargs ---> dictinary


def introduce(**kwargs):
    print(f"the type of **kwargs is {kwargs}")
    print(f"Hi my name is {kwargs['Name']} and I am {kwargs['age']} years old!")


introduce(Name="John", age=26, single=True)


def greeting(*args, **kwargs):
    print("the *args", args)
    print("the **kwargs", kwargs)


# call

greeting("Hi", True, 10, Name="John", age=26)


print("---- zip -----")

tuple1 = (10, 20, 30, 40)
tuple2 = ("a", "b", "c")

zipped = zip(tuple1, tuple2)
print(f"zipped :{zipped}")

result = list(zipped)
print("result:", result)
