num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
print("Sum:", num1 + num2)
print("Difference:",num1 - num2)

miles = float(input("Enter miles:"))
gallons = float(input("Enter gallons: "))
print("MPG:", miles / gallons)

def mpg(miles, gallons):
    return miles / gallons

print(mpg(300, 15))
print(mpg(250, 10))
print(mpg(150, 10))    