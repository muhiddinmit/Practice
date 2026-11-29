'''
(1) Working with lists
(2) List methods
(3) Lumbda function
(4) Enumerate, map, filter 

'''

print('===== Working with lists =====')

a = (20,30,40) # tuple
people = {"Name" : "John", "Age" : 25, "Country" :"USA"}  # dictionary
groups = ["MIT", "Devex", "Mashaqqat","Harvard"]  # list

print(f"the type of a : {type(a)}, the type of people : {type(people)}, the type of groups : {type(groups)}")

print('-----------------------')

for team in groups:
    print(f'team: {team}')

print(groups[::-1])
print(groups[1])
print(groups[1:3])

print("=========== List methods ==========")

# methods -> append()  insert()   pop () remove() del() clear() index() sort()

fruits = ['apple', 'orange', 'melon','kiwi','strawberry']

fruits.append("grap")
print(f'fruits : {fruits}')

print("----------------")
fruits.insert(2, "cherry")
print(fruits)

print('-----  pop()  -------')

fruits.pop()
print(fruits)

print('----------------')
fruits.remove("orange")
print(fruits)

print('----------')
fruits.pop(1)
print(fruits)


print("----------------")
size = len(fruits) -1
fruits.pop(size) 
print(fruits)


print("========== lumbda function ============")
# lumbda is a small anonymous function!

def calculate(x,y): return x**y

num1 = calculate(2,3)
print('num1:', num1)

people =[ ('Ali', 35), ("John", 30), ("Martin", 40),("Justin", 28)]
people.sort()
print(f"people(1) {people}")

# sort by age via lumbda function

people.sort(key = lambda person: person [1] )
print(f"people(2) sorted by age : {people}")