#
# 10 道具体题（都在你已学范围内，不超纲）
#
# 变形类
#
# 1. 不用第三个变量交换 `a`、`b` 的值（提示：先用加减法想，再想想 Python 有没有更短的写法）
# a = 100
# b = 200
#
# a = a + b
# b = a - b
# a = a - b
# print(a)
# print(b)


# 2. BMI 分级：<18.5 偏瘦、18.5–24 正常、24–28 偏胖、≥28 肥胖（练 elif 链 + 边界归属）
# bmi = int(input("bmi = "))
# if bmi < 18.5:
#     print("偏瘦")
# elif 18.5 <= bmi < 24:
#     print("正常")
# elif 24 <= bmi < 28:
#     print("偏胖")
# else:
#     print("肥胖")

# 3. 三个数里找最大值，不许用 `max()`（练 if 嵌套或 `and` 组合）
# a = int(input("a = "))
# b = int(input("b = "))
# c = int(input("c = "))
# if a > b and a > c:
#     print(a)
# elif b > a and b > c:
#     print(b)
# else:
#     print(c)


# **组合类**
# 4. 判断三角形类型：输入三条边，先判断能否构成三角形（任意两边之和大于第三边），再分等边 / C / 普通
# a = int(input("a = "))
# b = int(input("b = "))
# c = int(input("c = "))
# if a + b > c and a + c > b and b + c > a:
#     if a == b == c:
#         print("等边")
#     elif a == b or b == c or a == c:
#         print("等腰")
#     else:
#         print("普通")
# else:
#     print("不构成")



# 5. 快递运费：首重 1kg 内 10 元，续重每 kg 加 5 元，不足 1kg 按 1kg 算（和电价同构，但算法不同）
# kg = float(input("kg :"))
# if 0 <= kg <= 1:
#     first_cost = 10
#     print(f"cost{first_cost}yuan")
# else:
#     weight = int(kg)
#     if kg > weight:
#         weight += 1
#         first_cost = 10
#         total_cost = first_cost + (weight - 1) * 5
#         print(f"cost{total_cost}yuan")



# 6. 个税计算：5000 以内不缴，5000–8000 部分 3%，8000 以上部分 10%（阶梯累加，直接迁移电价的思路）
# salary = float(input("salary :"))
# if 0 <= salary <= 5000:
#     cost1 = 0
#     print(f"cost{cost1}yuan")
# elif 5000 < salary <= 8000:
#     cost2 = (salary - 5000) * 0.03
#     print(f"cost{cost2}yuan")
# else:
#     cost2 = 3000 * 0.03
#     cost3 = cost2 + (salary - 8000) * 0.1
#     print(f"cost{cost3}yuan")





# 7. 石头剪刀布：输入两个人的选择（`"石头"`/`"剪刀"`/`"布"`），判断谁赢（9 种组合，你得想办法减少分支）
# play1 = input("play1 :")
# play2 = input("play2 :")
# if play1 != play2:
#     if play1 == "剪刀" and play2 == "石头":
#         print("play2 win")
#     elif play1 == "石头" and play2 == "布":
#         print("play2 win")
#     elif play1 == "布" and play2 == "剪刀":
#         print("play2 win")
#     else:
#         print("play1 win")
# else:
#     print("平局")






# 8. ATM 取款：密码正确 **且** 金额 ≤ 余额 **且** 金额是 100 的整数倍，三个条件都满足才出钞
# password = int(input("password: "))
# ok_password = 000
# if password == ok_password:
#     print("密码正确")
# else:
#     print("密码错误")








#
# **盲写类**
# 9. 前天那道四则运算计算器，关掉代码从空白重写，限时 10 分钟
num1 = int(input("num1: "))
op = input("op: ")
num2 = int(input("num2: "))

match op:
    case "+":
        print(num1 + num2)
    case "-":
        print(num1 - num2)
    case "*":
        print(num1 * num2)
    case "/":
        if num2 == 0:
            print("除数不能为0")
        else:
            print(num1 / num2)
    case _:
        print("符号错误")
