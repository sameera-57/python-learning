
# ==========================================
# DAY 2 - PYTHON OPERATORS
# ==========================================

# Exercise 1: Arithmetic Operators
# Q1. Create two variables a = 25 and b = 4.
# Print their addition, subtraction, multiplication,
# division, floor division, modulus and exponentiation.
a=25
b=4
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a//b)
print(a%b)
print(a**b)

# Exercise 2: Comparison Operators
# Q2. Take two numbers from the user.
# Check and print:
# - Whether both numbers are equal.
# - Whether the first number is greater.
# - Whether the second number is greater.
# - Whether both numbers are different.

num1=int(input("Enter the first number :"))
num2=int(input("Enter the second number :"))
print("Equal:", num1 == num2)
print("First is greater:", num1 > num2)
print("Second is greater:", num1 < num2)
print("Different:", num1 != num2)

# Exercise 3: Logical Operators
# Q3. Create variables:
# age = 22
# has_degree = True
#
# Check the following conditions using logical operators:
# - Age is greater than or equal to 18 AND has a degree.
# - Age is less than 18 OR has a degree.
# - NOT has a degree.
# Print the results.
age =22
has_degree=True
print(age>=18 and has_degree)
print(age<18 or has_degree)
print(not has_degree)


# Exercise 4: Assignment Operators
# Q4. Create a variable number = 20.
# Perform the following operations one by one:
# - Add 5 using +=
# - Subtract 3 using -=
# - Multiply by 2 using *=
# - Divide by 4 using /=
# Print the value after every operation.
num = 20
print(num)
num +=5
print(num)
num -=3
print(num)
num *=2
print(num)
num /=4
print(num)
      

# Exercise 5: Simple Calculator
# Q5. Take two numbers from the user.
# Calculate and print:
# - Addition
# - Subtraction
# - Multiplication
# - Division
num1=int(input("Enter the first number :"))
num2=int(input("Enter the second number :"))
add =num1+num2
print("Addition: ",add)
sub =num1-num2
print("Substraction: ",sub)
div =num1/num2
print("Division: ",div)
mul =num1*num2
print("Multiplication: ",mul)

# Exercise 6: Remainder Checker
# Q6. Take a number from the user.
# Find its remainder when divided by 2.
# Print the remainder.
num =int(input("Enter a number: "))
remainder = num % 2
print(remainder)


# Exercise 7: Predict and Verify
# Q7. Without running the code first, predict the output.
# Then run it and verify your answer.

# x = 12
# y = 5
# print(x // y) 2
# print(x % y) 2
# print(x ** 2) 144


# Exercise 8: Logical Conditions
# Q8. Create two variables:
# temperature = 30
# is_raining = False
#
# Check:
# - Temperature is greater than 25 AND it is not raining.
# - Temperature is less than 20 OR it is raining.
# Print both results.
temperature = 30
is_raining = False
print(temperature>25 and (not is_raining))
print(temperature<20 or is_raining)