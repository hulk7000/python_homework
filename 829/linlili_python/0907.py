rows = 5

for i in range(rows):
    spaces = " " * (rows - i - 1)
    stars = "*" * (2 * i + 1)
    print(spaces + stars)


mood_index = int(input("what is your mood?: "))
if mood_index >= 60:
    print("you can play")
else:
    print("you can't play")


user_weight = float(input("Enter your weight in kg : "))
user_height = float(input("Enter your height in m : "))
user_bmi = user_weight / (user_height) **2
print("Your BMI is: " + str(user_bmi))


fruits = ["apple", "banana", "orange"]

for i in range(len(fruits)):
    print(i, fruits[i])


number = int(input("Enter a number: "))

if number % 2 == 0:
    print("The number is even")
else:
    print("The number is odd")


age = int(input("Enter your age: "))

if age >= 18:
    print("You are an adult")
else:
    print("You are under 18")


numbers = [10, 25, 7, 42, 18]

largest = numbers[0]

for number in numbers:
    if number > largest:
        largest = number

print("Largest number:", largest)


grade = int(input("Enter your grade: "))

if grade >= 90:
    print("A")
elif grade >= 80:
    print("B")
elif grade >= 70:
    print("C")
elif grade >= 60:
    print("D")
else:
    print("F")