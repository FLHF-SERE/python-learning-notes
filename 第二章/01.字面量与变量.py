# #字面量的写法
# print(100)#整数(int)
# print(3.14)#浮点数/小数(float)
# print(True)#布尔(bool)
# print(False)#布尔(bool)
# print("hello world")#字符串(str)
# print("--------------")#字符串(str)
# print(None)#空值(NoneType)
#
# #布尔类型本质也是整数类型T-1,F-0
# print(True + 1)
# print(False - 1)
# print(100 - 50)
# from ast import increment_lineno
# from email.mime import base

# #变量
# num = 1114.1
# print(num)
#
# num = num + 1
# print(num)

#案例
# base = 20.7
# incr = 50
# print("未来第一个月的播放量：", base + incr)
# print("未来第二个月的播放量：", base + incr + incr)



# #案例
# a = 10
# b = 20
# c = a
# a = b
# b = c
# print(a,b)


#练习：a = 100,b = 200,c = 300,现需要将这三个变量值进行交换，将a,b,c的值分别赋值给c,a,b,并将其输出到控制台
a = 100
b = 200
c = 300

d = a

a = b
b = c
c = d

print(c,a,b)
