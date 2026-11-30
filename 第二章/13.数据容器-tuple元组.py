# # 元组的基本操作---tuple：元素可以重复；有序；不可修改
# # 定义
# t1 = (1,2,3,4,5,0,9,8,7,6,5,1)
# print(t1)
# print(type(t1))
#
# # 索引
# print(t1[0])
# print(t1[-1])
#
#
# # 切片
# print(t1[0:4:1])
#
#
# # count():统计元素个数
# print(t1.count(1))
#
# # index():获取元素的索引位置（第一个元素的位置）
# print(t1.index(5))
#
#
# # 注意点：如果出现单个元素的元组，元素之后要加上逗号，比如(100,)
# t2 = ()
# print(t2)
# print(type(t2))
#
# t3 = (15,)
# print(t3)
# print(type(t3))


# # 组包与解包
# # 组包
# t1 = (5,7,9,10,2,23,12)
# t2 = 5,7,9,10,2,23,12
# print(t1)
# print(t2)
#
# # 解包
# # 基础解包,变量数与容器个数一致
# a,b,c,d,e,f,g = t1
# print(a,b,c,d,e,f,g)
#
# # 扩展解包（*收集剩余的所有元素，封装在列表list中）
# first,second,*other = t1
# print(first,second)
# print(other)
#
# *other,last2,last1 = t1
# print(other)
# print(last2,last1)


# a = 10
# b = 20
#
#
# b,a = a,b
# print(a)
# print(b)

a = 100
b = 200
c = 300

a,b,c = c,a,b
print(a)
print(b)
print(c)


















