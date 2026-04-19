import math

weight = float(input("enter your weight : "))
unit = input("enter the unit of the weight [K, L] : ")

if unit == "K":
    weight = weight / 2.205
    unit = "LBS."
    print(f"Your weight is {round(weight,1)} {unit}")
elif unit == "L":
    weight = weight * 2.205
    unit = "KGS."
    print(f"Your weight is {round(weight,1)} {unit}")
else:
    print("invalid unit")