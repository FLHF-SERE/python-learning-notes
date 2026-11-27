#for循环...遍历输入的字符串

# msg = input("输入字符串：")
# for i in msg:
#     print(i)
# else:
#     print("遍历结束")


# total = 0

# for i in range(1,101):
#     if i % 2 == 1:
#         total += i
# print(total)


# total = 0
# for i in range(100,501):
#     if i % 3 == 0:
#         total += i
# print(total)

#长方形打印

# m = int(input("长："))
# n = int(input("宽："))
# for j in range(n):
#     for i in range(m):
#         print("*", end="  ")  # end表示每一次输出以什么介绍；默认\n，表示换行。
#     print()


# 99乘法表
for j in range(1,10):
    for i in range(1,10):
        if i <= j:
            print(f"{i} * {j} = {i * j}", end=" ")
    print()














