num = input("Enter a number: ")
power = len(num)
total = 0
for digit_char in num:
    digit = int(digit_char)
    product = 1
    for i in range(power):
        product = product * digit      
    total = total + product
if total == int(num):
    print("Yes, it is an Armstrong number.")
else:
    print("No, it is not.")

