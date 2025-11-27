# Create variables
name = "Nadya"
age = 35
is_student = True

# Print variables
print(name)
print(age)
print(is_student)


country = "Tanzania"
population = 60_000_000
is_eu_member = None


# Print a sentence using them
print(f"{country} has a population of {population} and African member status is {is_eu_member}.")

#TASK 3 – VARIABLE 3
num1 = 15
num2 = 3

print("Sum:", num1 + num2)
print("Difference:", num1 - num2)
print("Product:", num1 * num2)
print("Quotient:", num1 / num2)

#TASK 4 – VARIABLE 4
first_name = "Nadya"
last_name = "MohamedAli"

full_name = first_name + " " + last_name
print(full_name)

#TASK 5 – VARIABLE 5
product_price = 50
product_quantity = 25

total_cost = product_price * product_quantity
print("Total cost:", total_cost)

#TASK 6 – VARIABLE 6
import math

radius = 5
area = math.pi * radius**2
print("Area of the circle:", area)


#TASK 7 – VARIABLE 7
birth_year = 1990
current_year = 2025

age = current_year - birth_year
print("Age:", age)

#ASK 8 – VARIABLE 8
celsius = 25
fahrenheit = (celsius * 9/5) + 32
print("Temperature in Fahrenheit:", fahrenheit)

#TASK 9 – VARIABLE 9
kilometers = 10
meters = kilometers * 1000
print("Distance in meters:", meters)


#TASK 10 – VARIABLE 10
monthly_salary = 2000
yearly_salary = monthly_salary * 12
print("Yearly salary:", yearly_salary)


#TASK 11 – METHODS 1
def square(number):
 return number ** 2
print(square(4))


#TASK 12 – METHODS 2
def print_info(name, age):
 print(f"My name is {name} and I am {age} years old.")
print_info("Nadia", 35)


#TASK 13 – METHODS 3
def multiply(a, b):
    return a * b
print(multiply(5, 3))


#TASK 14 – METHODS 4
def even_or_odd(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"
    print(even_or_odd(7))



#TASK 15 – METHODS 5
def largest_of_three(a, b, c):
    return max(a, b, c)
print(largest_of_three(5, 10, 7))

#16 – STRING MANIPULATION

text = " Python programming is awesome! "
text_stripped = text.strip()
length = len(text_stripped)
uppercase_text = text_stripped.upper()
replaced_text = text_stripped.replace("awesome", "powerful")

print(text_stripped)
print("Length:", length)
print(uppercase_text)
print(replaced_text)

#TASK 17 – ADVANCED STRING MANIPULATION
email = "nadya@example.com"

username = email.split("@")[0]
domain = email.split("@")[1]

print(f"Username: {username}")
print(f"Domain: {domain}")

#TASK 18
x = 44
y = 9

print("Addition:", x + y)
print("Subtraction:", x - y)
print("Multiplication:", x * y)
print("Division:", x / y)
print("Modulus:", x % y)