def add(num1,num2):
    return num1+num2
def sub(a,b):
    return a-b
def mul(c,d):
    return c*d
def div(e,f):
    return e/f

print("welcome to the math calclutor")
choice = int(input("enter \n1.add\n2.sub\n4div"))
no1 = int(input("enter first number"))
no2 = int(input("enter second number"))
if choice ==1:
   print(no1,"+",no2,"=",add(no1,no2))
elif choice ==2:
   print(no1,"-",no2,"=",sub(no1,no2))
elif choice ==3:
   print(no1,"*",no2,"=",mul(no1,no2))
elif choice ==4:
   print(no1,"/",no2,"=",div(no1,no2))
