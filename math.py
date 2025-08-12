import math

a = float(input("Enter the lenght of the side a: "))
b = float(input("Enter the lenght of the side b: "))

hypotenuse = math.sqrt(pow(a, 2) + pow(b, 2))

print(f"The length of the hypotenuse in the right triangle is: {round(hypotenuse, 2)}")