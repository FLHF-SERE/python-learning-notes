#模式匹配match...case
# day = input("day:")
#
# match day:
#     case "1":
#         print("work")
#     case "2":
#         print("work")
#     case "3":
#         print("work")
#     case "4":
#         print("work")
#     case "5":
#         print("work")
#     case "6"|"7":
#         print("sleep")
#     case _:
#         print("false")



# 四则运算
num1 = int(input("num1:"))
operator = input("operator:")
num2 = int(input("num2:"))

match operator:
    case "+":
        print(num1 + num2)
    case "-":
        print(num1 - num2)
    case "*":
        print(num1 * num2)
    case "/":
        if num2 == 0:
            print("false")
        else:
            print(num1 / num2)
    case _:
        print("false")
















