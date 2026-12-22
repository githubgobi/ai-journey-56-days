# String
name = "Gobi"

# Integer
age = 35

# Float
salary = 75000.50

# Boolean
is_developer = True

# None
experience = None

# F-string
message = f"My name is {name} and I am {age} years old."

# Print values and types
print(name, type(name))
print(age, type(age))
print(salary, type(salary))
print(is_developer, type(is_developer))
print(experience, type(experience))
print(message, type(message))

# List
skills = ["PHP", "Python", "Laravel"]

skills.append("FastAPI")

print(skills)
print(type(skills))
# Dictionary
developer = {
    "name": "Gobi",
    "experience": 11,
    "technology": "PHP"
}

print(developer)
print(type(developer))
print(developer["name"])

# Set
numbers = {1, 2, 3, 3, 4, 4}

print(numbers)
print(type(numbers))

numbers.add(3)
numbers.add(5)

print(numbers)

numbers.add(3)
numbers.add(5)

print(numbers)

#conditions

if developer["name"] == "Gobi":
    print("Hello Gobi")

if developer["name"] == "Gobi":
    print("Hello Gobi")
else:
    print("Hello Unknown")

if developer["name"] == "Gobi":
    print("Hello Gobi")
elif developer["name"] == "John":
    print("Hello John")
else:
    print("Hello Unknown")

    # Loop
for skill in skills:
    print(skill)

    #while loop with break and continue
count = 0    
while count < 10:
    count += 1
    if count == 5:
        continue
    if count == 8:
        break
    print(count)

    #Concept of exception handling
try:
    print(10/0)
except ZeroDivisionError:
    print("Can't divide by zero")

try:
    print(10/0)
except:
    print("Something went wrong")

# List comprehension
squares = []

for number in range(1, 6):
    squares.append(number * number)

print(squares)

#boolean
print(bool(0))  # False
print(bool(1))  # True

tasks = [
    {"title": "Read docs", "done": False, "id": 1},
    {"title": "Buy milk", "done": True, "id": 2},
    {"title": "Call mom", "done": False, "id": 3}
]

for task in tasks:
    for key, value in task.items():
        if isinstance(value, bool):
            value = "Done" if value else "Not Done"
        print(f"{key}: {value}")