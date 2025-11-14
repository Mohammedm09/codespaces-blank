shape = input("I can calculate the area of a shape for you. Which shape do you want me to calculate the area of? ")

if shape.lower == "circle":
    Measurment1 = int(input("What is the first measurment? "))
    Measurment2 = int(input("What is the second measurment? "))
    area = 3.14 * (Measurment1 * Measurment1)
elif shape.lower == "square":
    Measurment1 = int(input("What is the first measurment? "))
    Measurment2 = int(input("What is the second measurment? "))
    area = Measurment1 * Measurment2
elif shape.lower == "rectangle":
    Measurment1 = int(input("What is the first measurment? "))
    Measurment2 = int(input("What is the second measurment? "))
    area = Measurment1 * Measurment2
elif shape.lower == "triangle":
    Measurment1 = int(input("What is the first measurment? "))
    Measurment2 = int(input("What is the second measurment? "))
    area = (Measurment1 * Measurment2) / 2
else:
    print("I can not calculate that")

print(area)