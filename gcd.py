n1=int(input("ENter the 1 st no: "))
n2=int(input("ENter the 2nd no: "))
for i in range(1,min(n1,n2)+1):
	if n1%i==0 and n2%i==0:
		gcd=i
print(gcd)
