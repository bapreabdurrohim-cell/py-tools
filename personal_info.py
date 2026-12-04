print("===============")
print("    welcome      ")
print("===============")

print("made by rafe")

name = input("enter your name ")
age = int(input("enter your age  "))
address = input("enter your address ")
print("________________________")
print(f"your name is|{name}")
print(f"your age is {age}")
print(f"your address is {address }")

y = input(" If all the information you provided is true then write yes   ").lower()
if y == "yes":
    print(" OK, we have received your information")
elif y == "no":
    print("okay")
else:
    print(" Enter your correct ")
