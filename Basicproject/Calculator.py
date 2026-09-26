operator = input("Enter an operator(+ - / *) :")
num1 = float(input("Enter value one :"))
num2 = float(input("Enter value two :"))

if operator == "+":
    print(round(num1+num2))
elif operator == "-":
    print(round(num1-num2))
elif operator == "*":
    print(round(num1*num2))
elif operator == "/":
    print(round(num1/num2))
else :
    print("Enter valid operator")