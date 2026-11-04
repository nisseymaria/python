starts=int(input("Enter the starting limit : "))
ends=int(input("Enter the ending limit : "))
num=[]
for i in range(starts,ends):
	for j in range(32,100):
		if i==j*j and i%2==0:
			num.append(i)
		else:
			print("error")
print(num)
