# # if条件判断
# score = 700
# if score > 680:
#     print("欢迎来到清华大学")
#     print("恭喜")
# print("==========")


# # if案例：账号密码登录
# ok_account = "111"
# ok_password = "000"
# # 1.输入账号密码
# account = input("账号：")
# password = input("密码：")
# # 2.判断账号密码是否正确：正确则进入b站
# if account == ok_account and password == ok_password:
#     print("登陆成功")
#     print("进入到b站首页")
# # 3.错误则提示账号或密码错误
# if account != ok_account or password != ok_password:
#     print("登陆失败！！！")
#     print("账号或密码错误！！！")



# # if...else...案例：账号密码登录
# ok_account = "111"
# ok_password = "000"
# # 1.输入账号密码
# account = input("账号：")
# password = input("密码：")
# # 2.判断账号密码是否正确：正确则进入b站（if），错误则提示账号或密码错误（else）
# if account == ok_account and password == ok_password:
#     print("登陆成功")
#     print("进入到b站首页")
# else:
#     print("登陆失败！！！")
#     print("账号或密码错误！！！")


# # 练习：闰平年判断
# year = int(input("输入年份："))
# if year % 4 == 0 and year % 100 != 0 or year % 400 == 0:
#     print(f"{year}年是闰年")
# else:
#     print(f"{year}年是平年")

# 练习
# #1奇偶数
# num = int(input("num = "))
# if num % 2 == 0:
#     print(f"{num}为偶数")
# else:
#     print(f"{num}为奇数")

# #2是否成年
# age = int(input("age:"))
# if age >= 18:
#     print("已成年")
# else:
#     print("未成年")

# #3正负数（不考虑0）
# num = int(input("num = "))
# if num > 0:
#     print(f"{num}是正数")
# else:
#     print(f"{num}是负数")

#4及格线
# num = int(input("num = "))
# if num >= 60:
#     print(f"{num}是及格")
# else:
#     print(f"{num}是不及格")

#正负数if...elif...else（考虑0）
# num = int(input("num = "))
# if num > 0:
#     print(f"{num}是正数")
# elif num < 0:
#     print(f"{num}是负数")
# else:
#     print(f"{num}是0")


#练习
#1考试等级
# score = int(input("请输入成绩："))
# if score >= 85:
#     print("成绩优秀")
# elif 60 <= score < 85:
#     print("成绩合格")
# else:
#     print("成绩不合格")

#2商品价格折扣
# account = int(input("请输入总金额："))
# if account >= 500:
#     print("享受8折优惠")
# elif 300 <= account < 500:
#     print("享受9折优惠")
# elif 100 <= account < 300:
#     print("享受9.5折优惠")
# else:
#     print("无折扣")


#三角形类型判断

#年度用电电费计算
# kwh = int(input("用电总量："))
# if kwh <= 2880:
#     first_cost = kwh * 0.4883
#     print(f"费用为{first_cost}元")
# elif 2880 < kwh <= 4800:
#     first_cost = 2880 * 0.4883
#     second_cost = first_cost + (kwh - 2880) * 0.5383
#     print(f"费用为{second_cost}元")
# else:
#     first_cost = 2880 * 0.4883
#     second_cost = first_cost + 1920 * 0.5383
#     total_cost = second_cost + (kwh - 4800) * 0.7883
#     print(f"费用为{total_cost}元")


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



#循环
# while循环



# for循环
# 嵌套循环













