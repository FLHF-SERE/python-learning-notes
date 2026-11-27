#四则运算
a = int(input("a = "))
op = input("op(+-*/) = ")
b = int(input("b = "))
if op == "+":
    print(a + b)
elif op == "-":
    print(a - b)
elif op == "*":
    print(a * b)
elif op == "/":
    if b == 0:
        print("除数不能为0")
    else:
        print(a / b)
else:
    print("op错误")





