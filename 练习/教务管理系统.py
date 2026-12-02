"""
采用面向对象的编程思想，完成教务管理系统的开发。教务管理系统可以管理在校学生的成绩信息，通过控制台菜单与用户交互，具体的功能如下：
    1. 添加学生成绩：根据输入的学生姓名、语文成绩、数学成绩、英语成绩，记录在系统中
        1.1 输入学生姓名、语文成绩、数学成绩、英语成绩
        1.2 检查学生姓名是否已存在, 如果学生不存在, 再添加 (存在则, 不添加)
        1.3 验证成绩范围（0-100分）
        1.4 创建学生对象并添加到系统
    2. 修改学生成绩：根据输入的学生姓名，修改对应的学生成绩
        2.1 输入要修改的学生姓名
        2.2 根据姓名查找该学生, 显示该生当前成绩信息
        2.3 输入新的语文、数学、英语成绩
        2.4 更新学生成绩数据
    3. 删除学生成绩：根据输入的学生姓名，删除对应的学生成绩
    4. 查询指定学生成绩：根据输入的学生姓名，查找对应的学生成绩，并输出
        4.1 输出格式为: "姓名：张三 | 语文：85 | 数学：90 | 英语：88 | 总分：263"
    5. 展示全部学生成绩：展示出系统中所有学生的成绩
    6. 统计班级成绩：统计班级语文、数学、英语的成绩的最高分、最低分和平均分，以及语文、数学、英语最高分和最低分的学生姓名
    7. 退出系统：结束程序
"""
# 结构 educational_administration_management_system = {"张三": {"chinese": 85, "math": 90, "english": 88},...}

students_system = {}

print("欢迎使用教务管理系统")
menu = """
1. 添加学生成绩
2. 修改学生成绩
3. 删除学生成绩
4. 查询指定学生成绩
5. 展示全部学生成绩
6. 统计班级成绩
7. 退出系统
"""


while True:
    print(menu)
    choice = input("请选择操作：")
    match choice:
        case "1":
            student_name = input("请输入学生姓名：")
            chinese_score = int(input("请输入语文成绩："))
            while chinese_score < 0 or chinese_score > 100:
                print("成绩范围无效，请重新输入")
                chinese_score = int(input("请输入语文成绩："))
            math_score = int(input("请输入数学成绩："))
            while math_score < 0 or math_score > 100:
                print("成绩范围无效，请重新输入")
                math_score = int(input("请输入数学成绩："))
            english_score = int(input("请输入英语成绩："))
            while english_score < 0 or english_score > 100:
                print("成绩范围无效，请重新输入")
                english_score = int(input("请输入英语成绩："))
            if student_name in students_system:
                print("学生已存在，请勿重复添加")
            else:
                students_system[student_name] = {"chinese": chinese_score, "math": math_score, "english": english_score}
                print("添加成功")
        case "2":
            student_name = input("请输入需要修改的学生姓名：")
            if student_name not in students_system:
                print("学生不存在，请重新输入")
                continue
            score = students_system[student_name]
            print(f"当前成绩 → 语文：{score['chinese']} | 数学：{score['math']} | 英语：{score['english']}")
            chinese_score = int(input("请输入新的语文成绩："))
            while chinese_score < 0 or chinese_score > 100:
                print("成绩范围无效，请重新输入")
                chinese_score = int(input("请输入新的语文成绩："))
            math_score = int(input("请输入新的数学成绩："))
            while math_score < 0 or math_score > 100:
                print("成绩范围无效，请重新输入")
                math_score = int(input("请输入新的数学成绩："))
            english_score = int(input("请输入新的英语成绩："))
            while english_score < 0 or english_score > 100:
                print("成绩范围无效，请重新输入")
                english_score = int(input("请输入新的英语成绩："))
            students_system[student_name] = {"chinese": chinese_score, "math": math_score, "english": english_score}
            print("修改成功")
        case "3":
            student_name = input("请输入需要删除的学生姓名：")
            if student_name not in students_system:
                print("学生不存在，请重新输入")
                continue

            del students_system[student_name]
            print("删除成功")
        case "4":
            student_name = input("请输入需要查询的学生姓名：")
            if student_name not in students_system:
                print("学生不存在，请重新输入")
            else:
                student_score = students_system[student_name]
                print(f"姓名：{student_name} | 语文：{student_score['chinese']} | 数学：{student_score['math']} | 英语：{student_score['english']} | 总分：{student_score['chinese'] + student_score['math'] + student_score['english']}")

        case "5":
            for student_name, student_score in students_system.items():
                print(f"姓名：{student_name} | 语文：{student_score['chinese']} | 数学：{student_score['math']} | 英语：{student_score['english']} | 总分：{student_score['chinese'] + student_score['math'] + student_score['english']}")
        case "6":
            if not students_system:
                print("系统里还没有学生成绩")
                continue

            # 第一步：把三科成绩分别收集成三个列表
            chinese_all = []
            math_all = []
            english_all = []
            for s in students_system.values():
                chinese_all.append(s["chinese"])
                math_all.append(s["math"])
                english_all.append(s["english"])

            # 第二步：语文
            hi = max(chinese_all)
            lo = min(chinese_all)
            avg = sum(chinese_all) / len(chinese_all)
            print(f"语文：最高 {hi}，最低 {lo}，平均 {avg:.1f}")
            for name, s in students_system.items():
                if s["chinese"] == hi:
                    print(f"    语文最高分：{name}（{hi}）")
                if s["chinese"] == lo:
                    print(f"    语文最低分：{name}（{lo}）")

            # 数学
            hi = max(math_all)
            lo = min(math_all)
            avg = sum(math_all) / len(math_all)
            print(f"数学：最高 {hi}，最低 {lo}，平均 {avg:.1f}")
            for name, s in students_system.items():
                if s["math"] == hi:
                    print(f"    数学最高分：{name}（{hi}）")
                if s["math"] == lo:
                    print(f"    数学最低分：{name}（{lo}）")

            # 英语
            hi = max(english_all)
            lo = min(english_all)
            avg = sum(english_all) / len(english_all)
            print(f"英语：最高 {hi}，最低 {lo}，平均 {avg:.1f}")
            for name, s in students_system.items():
                if s["english"] == hi:
                    print(f"    英语最高分：{name}（{hi}）")
                if s["english"] == lo:
                    print(f"    英语最低分：{name}（{lo}）")

        case "7":
            print("退出系统")
            break
        case _:
            print("无效的选择，请重新输入")























