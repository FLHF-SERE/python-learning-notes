# 关键字：break 只能出现在循环中，表示结束、跳出循环（break跳出循环是，while后面的else将不会执行）
# 关键字：continue：只能够出现在循环中，表示中断本次循环，直接进入下一次循环


# count = 0
#
# while count < 5:
#     username = input("username:")
#     password = input("password:")
#     if username == "" or password == "":
#         print("账号或密码不能为空")
#         continue
#     if username == "123" and password == "123":
#         print("登录成功")
#         break
#
#     count += 1
#     print("账号或密码错误")
# else:
#     print("账号和密码输错5次")



count = 0
while count < 5:
    username = input("username:")
    password = input("password:")

    # 空输入，不消耗次数
    if username == "" or password == "":
        print("账号或密码不能为空")
        continue

    # 登录成功
    if username == "123" and password == "123":
        print("登录成功")
        break

    # 密码错误，次数+1
    count += 1
    print("账号或密码错误")
else:
    # while的else：只有循环正常结束（没有break）才执行
    print("账号和密码输错5次，禁止登录！")
