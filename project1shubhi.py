a=int(input("enter a number:"))
b=int(input("enter a number:"))
print(a+b)
print(a*b)
print(a/b)
print(a-b)'''

choice=int(input("\n 1.Add \n 2.subtract \n 3.divide \n 4.Multiply \n"))
a=int(input("Enter a number value : "))
b=int(input("Enter a number value :"))

if choice==1:
    print(a+b)
elif choice==2:
    print(a-b)
elif choice==3:
    print(a*b)
elif choice==4:
    print(a/b)
else:
    print("you entered a wrong input")

