#数据列表-list
# s = []
# 索引
# 修改
# 删除...del s[]
#切片    s{start:end:step}

# # 列表list的常见方法
# s = [1,2,3,5,7,3,6,8,9]
#
# # append()，在列表尾部追加元素
# s.append(25)
# print(s)
# # insert()，在指定索引之前插入元素
# s.insert(2,50)
# print(s)
# # remove()，移除列表中第一个匹配到的元素
# s.remove(3)
# print(s)
# # pop()，删除列表中指定索引位置的元素并返回（如果未指定，默认删除最后一个）
# e = s.pop(1)
# print(e)
# e = s.pop()
# print(e)
# print(s)
# # sort()，排序
# s.sort()
# print(s)
# # reverse()，反转列表元素
# s.reverse()
# print(s)



# 案例
# count = 0
# s = []
# while count < 10:
#     usernum = input("num:")
#     if usernum == "":
#         print("输入不能为空")
#         continue
#     s.append(int(usernum))
#     count += 1
# print(s)
# s.sort()
# print(s)
# print(max(s))
# print(min(s))
# average = sum(s)/len(s)#sum求和；len（length）获取元素的个数（列表的长度）
# print(average)


# 案例2
# num_list1 = [19,23,54,64,875,20,109,232,123,54]
# num_list2 = [55,80,72,35,60,123,54,29,91]
# for num in num_list2:
#     num_list1.append(num)
# num_list1.sort()
# print(num_list1)
#
# new_list = []
# for num in num_list1:
#     if num not in new_list:#in（运算符）判断元素是否存在与列表中，如果存在则返回True；不存在则返回False
#         new_list.append(num)
# print(new_list)


#2
# num_list1 = [19,23,54,64,875,20,109,232,123,54]
# num_list2 = [55,80,72,35,60,123,54,29,91]
# #解包：将列表这一类容器解开成一个一个独立的元素
# #组包：将多个值合并到一个容器
# num_list = [*num_list1, *num_list2]
# print(num_list)
#
#
# new_list = []
# for num in num_list:
#     if num not in new_list:#in（运算符）判断元素是否存在与列表中，如果存在则返回True；不存在则返回False
#         new_list.append(num)
# print(new_list)

#3
# num_list1 = [19,23,54,64,875,20,109,232,123,54]
# num_list2 = [55,80,72,35,60,123,54,29,91]
#
# num_list = num_list1 + num_list2
# print(num_list)
#
#
# new_list = []
# for num in num_list:
#     if num not in new_list:#in（运算符）判断元素是否存在与列表中，如果存在则返回True；不存在则返回False（用法：元素in列表）
#         new_list.append(num)
# print(new_list)


#1.生成1-20的平方列表
# list1 = []
# for i in range(21):
#     list1.append(i ** 2)
# print(list1)
# #2.从如下数字列表中提取所有偶数，并计算其平方，组成一个新的列表
# new_list = []
# for num in list1:
#     if num % 2 == 0:
#         new_list.append(num ** 2)
# print(new_list)


# 列表推导式  ...  按照一定规则快速生成一个列表的方法 ... 语法格式1：[要插入的值 for i in 序列/列表]
num_list = [i ** 2 for i in range(1,21)]
print(num_list)
# 语法格式2：[要插入的值 for i in 序列/列表 if 条件]
new_list = [i ** 2 for i in num_list if i % 2 == 0]
print(new_list)










