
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