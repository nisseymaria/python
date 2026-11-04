age=int(input("Enter the age : "))
el= lambda age:"eligible to vote" if age >= 18 else "not eligible to vote"
print(el(age))
