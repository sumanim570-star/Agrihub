

from itertools import count


age = int(input("what is your age?"))
age = 18
if age >= 18:
    print("you are an adult.")
else:
    print("you are a minor.") 

fruits = ["apple", "banana", "cherry", "date", "elderberry"]
mixed = [1, "two", 3.0, True, None]

print(fruits[0])
print(fruits[1])
print(fruits[2]) 

fruits.append("orange")
fruits.insert(2, "pineapple")
fruits.remove("banana")

for fruit in fruits:
    print(f"i like {fruit}")

count = 1
while count <= 5:
    print(f"count is: {count}")
    count += 1
         