# s1 = ["s001", "s002", "s003", "s004", "s005", "s006", "s007", "s008", "s009", "s010"]
# s2 = ["王林","李慕婉","十三","曾牛","周轶","王卓","红蝶","许立国","许木","遁天"]
# t1 = [85,92,78,88,95,76,89,75,86,66]
# t2 = [92,88,85,79,96,82,91,69,89,59]
# t3 = [78,95,82,91,89,77,94,82,98,72]
# # 1.计算每个学生的总分、各科平均分，然后一并输出
# for i in range(len(s1)):
#     total = t1[i] + t2[i] + t3[i]
#     average = total / 3
#     print(f"学号{s1[i]}，{s2[i]}同学，总分{total}，平均分{average}")
# print(f"语文平均分：{sum(t1)/len(t1)}")
# print(f"数学平均分：{sum(t2)/len(t2)}")
# print(f"英语平均分：{sum(t3)/len(t3)}")
# # 2.统计各科成绩的最低分和最高分，并输出
# print(f"语文最高分{max(t1)}，最低分{min(t1)}")
# print(f"数学最高分{max(t2)}，最低分{min(t2)}")
# print(f"英语最高分{max(t3)}，最低分{min(t3)}")
#
# # 3.查找成绩优秀（平均分大于90）的学生，并输出
# for i in range(len(s1)):
#     total = t1[i] + t2[i] + t3[i]
#     average = total / 3
#     if average > 90:
#         print(f"{s2[i]}同学成绩优秀")





# ids = ["s001", "s002", "s003", "s004", "s005", "s006", "s007", "s008", "s009", "s010"]
# names = ["王林","李慕婉","十三","曾牛","周轶","王卓","红蝶","许立国","许木","遁天"]
# chinese = [85, 92, 78, 88, 95, 76, 89, 75, 86, 66]
# math    = [92, 88, 85, 79, 96, 82, 91, 69, 89, 59]
# english = [78, 95, 82, 91, 89, 77, 94, 82, 98, 72]
#
# # 1. 每人总分与平均分，各科平均分
# for i in range(len(ids)):
#     total = chinese[i] + math[i] + english[i]
#     print(f"{ids[i]} {names[i]}：总分 {total}，平均分 {total / 3:.1f}")
# print(f"语文平均分：{sum(chinese)/len(chinese)}")
# print(f"数学平均分：{sum(math)/len(math)}")
# print(f"英语平均分：{sum(english)/len(english)}")
# # 2. 各科最高最低
# print(f"语文：最高 {max(chinese)}，最低 {min(chinese)}")
# print(f"数学：最高 {max(math)}，最低 {min(math)}")
# print(f"英语：最高 {max(english)}，最低 {min(english)}")
#
# # 3. 平均分 > 90
# for i in range(len(ids)):
#     average = (chinese[i] + math[i] + english[i]) / 3
#     if average > 90:
#         print(f"{names[i]}同学，平均分 {(chinese[i] + math[i] + english[i]) / 3:.1f}，成绩优秀")




students = (
    ("s001", "王林", 85, 92, 78),
    ("s002", "李慕婉", 92, 88, 95),
    ("s003", "十三", 78, 85, 82),
    ("s004", "曾牛", 88, 79, 91),
    ("s005", "周轶", 95, 96, 89),
    ("s006", "王卓", 76, 82, 77),
    ("s007", "红蝶", 89, 91, 94),
    ("s008", "许立国", 75, 69, 82),
    ("s009", "许木", 86, 89, 98),
    ("s010", "遁天", 66, 59, 72),
)
print("学号\t\t姓名\t\t语文\t\t数学\t\t英语\t\t总分\t\t平均分")

# 方式一
# for s in students:
#     total = s[2] + s[3] + s[4]
#     average = total / 3
#     print(f"{s[0]} \t {s[1]} \t {s[2]} \t {s[3]} \t {s[4]} \t {total} \t {average:.1f}")

# 方式二：元组的解包
for student_id, name, chinese, math, english in students:
    total = chinese + math + english
    average = total / 3
    print(f"{student_id} \t {name} \t {chinese} \t {math} \t {english} \t {total} \t {average:.1f}")


chinese_scores = [s[2] for s in students]
math_scores    = [s[3] for s in students]
english_scores = [s[4] for s in students]
print(chinese_scores)
print(math_scores)
print(english_scores)
print(f"语文最高分：{max(chinese_scores)}，最低分：{min(chinese_scores)}，平均分：{sum(chinese_scores)/len(chinese_scores):.1f}")
print(f"数学最高分：{max(math_scores)}，最低分：{min(math_scores)}，平均分：{sum(math_scores)/len(math_scores):.1f}")
print(f"英语最高分：{max(english_scores)}，最低分：{min(english_scores)}，平均分：{sum(english_scores)/len(english_scores):.1f}")

# 方式一
# for s in students:
#     total = s[2] + s[3] + s[4]
#     average = total / 3
#     if average > 90:
#         print(f"{s[1]}同学，平均分 {average:.1f}，成绩优秀")

# 方式二

for student_id, name, chinese, math, english in students:
    total = chinese + math + english
    average = total / 3
    if average > 90:
        print(f"{name}同学，平均分 {average:.1f}，成绩优秀")





