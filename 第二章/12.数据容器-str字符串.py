# 字符串 基本操作 --->不可变（无法修改），有序性，可迭代性
# s = "hello-Python"
# # 索引
# print(s[4])
# print(s[-8])
#
# # 可迭代性(可以遍历)
# for i in s:
#     print(i)
#
# # 切片  s[开头:结尾:步长]
# # 步长 正数：从前往后数；负数：从后往前数
# print(s[-1:-7:-2])
# print(s[::-1])


# s = "   Hello-World-Hello-Python   "
#
# # find()在字符串中查找字串，返回第一次出现的索引位置，找不到返回-1
# index = s.find("-")
# print(index)
# # count()统计子串在字符串出现的次数
# c = s.count("o")
# print(c)
# # upper()所有字母转换为大写
# su = s.upper()
# print(su)
# # lower()所有字母转换为小写
# sl = s.lower()
# print(sl)
# # split()将字符串按指定分隔符分割成列表
# slist = s.split("-")
# print(slist)
# # strip()去除字符串两端的空白字符或指定字符
# ss = s.strip()
# print(ss)
# # replace()将字符串中的指定子串替换为新的子串
# sr = s.replace("-", "_")
# print(sr)
# # startswith()endswith()检查字符串是否以指定子串开头/结尾，返回bool值
# print(s.startswith("Hello"))
# print(s.endswith("World"))
#
# print("----------------")
# print(s)#不可变

# 案例
# 1
# name = input("请输入邮箱：")
# if name.count("@") == 1 and name.count(".") >= 1:
#     print("格式正确")
# else:
#     print("格式错误")


# 2 运算符in
# name = input("请输入邮箱：")
# if name.count("@") == 1 and "." in name:
#     print("格式正确")
# else:
#     print("格式错误")



# 练习1
# s = input("请输入文本：")
# if s == s[::-1]:
#     print("是回文")
# else:
#     print("不是回文")

# 练习2
# list1 = []
# for _ in range(10):
#     s = input("请输入文本：")
#     list1.append(s[::-1].upper())
# print(list1)
# for i in list1:
#     print(i)


# 通讯录
# 1.添加联系人
names = ["张三","李四","王五"]
phones = ["123","234","345"]

while True:
    print("停止输入请在姓名和电话处填0")
    name = input("姓名：")
    phone = input("电话：")

    if name == "" or phone == "":
        print("输入不能为空!!!")
        continue
    elif name == "0" or phone == "0":
        print("联系人添加完成")
        break
    names.append(name)
    phones.append(phone)
for i in range(len(names)):
    print(f"{names[i]}-{phones[i]}")
print(f"共{len(names)}个联系人")

# 2.查找联系人
print("查询请输入姓名,结束查询输入0")
while True:
    name1 = input("需要查询的联系人:")

    if name1 == "0":
        print("结束查询")
        break
    if name1 in names:
        print(f"{name1}-{phones[names.index(name1)]}")
        print("继续查询请输入姓名,结束查询输入0")
    elif name1 == "":
        print("输入不能为空")
    else:
        print("查无此人")
        print("继续查询请输入姓名,结束查询输入0")

















