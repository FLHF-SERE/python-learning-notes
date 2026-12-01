# set 集合---无序的，不可重复，可修改的数据容器


#
# s1 = {5,8,19,88,74,56,5,33,65,88}
# print(s1)
# print(type(s1))
#
#
# # 定义空集合
# s2 = set()
# print(s2)
# print(type(s2))

# # 常见操作
# # add添加元素到集合中
# s1 = {5,8,19,88,74,56,5,33,65,88}
# s1.add(100)
# print(s1)
#
# # remove 删除集合中的指定元素（指定元素不存在时，报错）
# s1.remove(88)
#
# print(s1)
#
# # pop 随机删除集合中的一个元素并返回
# e = s1.pop()
#
# print(e)
# print(s1)
# # clear 删除集合中的所有元素
# s1.clear()
#
# print(s1)
#
# # difference / - 求取两个集合的差集（包含在第一个集合中但不在第二个集合中的元素）
# s1 = {5,8,19,88,74,56,5,33,65,88}
# s2 = {3,4,7,88,56,19,5,98,45,27}
# print(s1.difference(s2))
# print(s2.difference(s1))
#
# # union / | 求取两个集合的并集（包含在两个集合中的元素）
# s1 = {5,8,19,88,74,56,5,33,65,88}
# s2 = {3,4,7,88,56,19,5,98,45,27}
# print(s1.union(s2))
#
# intersection / & 求取两个集合的交集（包含在两个集合中的元素）
# s1 = {5,8,19,88,74,56,5,33,65,88}
# s2 = {3,4,7,88,56,19,5,98,45,27}
# print(s1.intersection(s2))


# 选修足球学生名单
football_set = {"王林", "曾牛", "徐立国", "遁天", "天运子", "韩立", "厉飞雨", "乌丑", "紫灵"}
# 选修篮球学生名单
basketball_set = {"张铁", "墨居仁","王林", "姜老道", "曾牛", "王蝉", "韩立", "天运子", "李化元", "厉飞雨", "云露"}
# 选修法语学生名单
french_set = {"许木", "王卓", "十三", "虎咆", "姜老道", "天运子",  "红蝶", "厉飞雨", "韩立", "曾牛"}
# 选修艺术学生名单
art_set = { "遁天", "天运子", "韩立", "虎咆", "姜老道", "紫灵"}

# 1.同时选修法语和艺术---intersection / &
print(french_set.intersection(art_set))
print(french_set & art_set)

# 2.同时选修四门课程---intersection / &
print(football_set.intersection(basketball_set.intersection(french_set.intersection(art_set))))
print(football_set & basketball_set & french_set & art_set)

# 3.找出选修足球，但是没有选修篮球的学生---difference / -
print(football_set.difference(basketball_set))
print(football_set - basketball_set)

# 集合推导式----快速生成集合的方法
# {表达式 for 元素 in 集合}
# {表达式 for 元素 in 集合 if 条件}
fb_set = {s for s in football_set if s not in basketball_set}
print(fb_set)


# 4.统计每一个学生选修的课程数量 union / |
student_set = football_set | basketball_set | french_set | art_set

all_list = [*football_set, *basketball_set, *french_set, *art_set]

for s in student_set:
    print(f"{s}, 选修了{all_list.count(s)}门课程")


