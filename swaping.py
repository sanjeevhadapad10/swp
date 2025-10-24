a = int(input("enter the  firstnumber: "))
b = int (input("enter the  second number"))
print(f"before swapping:\na ={a}\nb ={b}")
a= a+b
b=a-b
a=a-b
print(f"after swapping:\na ={a}\nb ={b}")