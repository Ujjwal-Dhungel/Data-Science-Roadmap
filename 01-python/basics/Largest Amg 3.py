#if elif else
num1=int(input("Enter first number"))
num2=int(input("Enter second number"))
num3=int(input("Enter Third number"))
if(num1>num2 & num1>num3):
    print(f"Frist number is larger{num1}")
elif(num2>num1 & num2>num3):
    print(f"Second number is larger{num2}")
else:
    print(f"Third number is larger")
    