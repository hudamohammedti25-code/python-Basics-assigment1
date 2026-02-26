 # 1) Determine positive, negative, or zero
number = float(input("Enter a number: "))
if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")

# 2) Calculate average of 3 values
v1 = float(input("Enter value 1: "))
v2 = float(input("Enter value 2: "))
v3 = float(input("Enter value 3: "))
average = (v1 + v2 + v3) / 3
print("The average result is:", average)

# 3) Adult or Not
age = int(input("Enter age: "))
if age >= 17:
    print("Adult")
else:
    print("Minor")

# 4) Simple Discount
price = float(input("Enter the item price: "))
if price >= 100000:
    discount = price * 0.10
    total = price - discount
else:
    total = price
print("The total payment is:", total)

# 5) Largest of 2 numbers
n1 = float(input("Enter number 1: "))
n2 = float(input("Enter number 2: "))
if n1 > n2:
    print("The largest number is:", n1)
else:
    print("The largest number is:", n2)