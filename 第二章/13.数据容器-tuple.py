# # 元组基本操作 - tuple
# # 有序 可重复 不可修改
#
# # 定义
# t1 = (20, 40, 15, 66, 20, 80)
# print(t1)
# print(type(t1))
#
# # 索引访问
# print(t1[0])
# print(t1[-1])
#
# # 不可修改
# # t1[0] = 2
#
# # 切片
# print(t1[:5])
# print(t1.count(20))
# print(t1.index(20)) # 返回第一次出现的位置，若没有则会报错
#
# # 注意
# t2 = () # 定义空元组
# print(t2)
# print(type(t2))
#
# # 定义一个元素的元组
# t3 = (100,) # 必须加一个逗号表示元组

# print("============元组的组包和解包=============")
# # 元组的组包和解包
# # 组包 将多个值合并到一个容器中
# t1 = (5, 7, 9, 1)
# t2 = 5, 7, 9, 1  # 同上
#
# # 基础解包 将容器中的元素赋给多个变量(变量数量要与元组中元素数量相等)
# a, b, c, d = t1
# print(a, b, c, d)
#
# # *扩展解包
# x, *y, z = t1 # x接收第一个，z接收最后一个，y接收剩余所有元素并生成一个列表
# s, *o = t1
# *w, e = t1
# print(x, y, z)
# print(s, o)
# print(w, e)
# # *test1, *test2 = t1 # 只能有一个*


# # 交换a,b
# a = 10
# b = 20
# # a, b = b, a
# a, b = (b, a)  # b, a是一次组包操作 赋值时进行一次解包操作
# print(a, b)

# # 交换a,b,c->c,a,b
# a = 10
# b = 20
# c = 30
# # c, a, b = a, b, c
# c, a, b = (a, b, c)
# print(a, b, c)


# 案例 录入10个学生的信息以及各科成绩，
# 1、计算每个学生的总分和平均分并输出
# 2、计算各科的最低分、最高分、平均分并输出
# 3、查找成绩优秀（平均分大于90）的学生并输出
students = (
    ("s001", "王林", 85, 92, 78),
    ("s002", "李沐婉", 92, 88, 95),
    ("s003", "十三", 78, 85, 82),
    ("s004", "曾牛", 88, 79, 91),
    ("s005", "周轶", 95, 96, 89),
    ("s006", "王卓", 76, 82, 77),
    ("s007", "红蝶", 89, 91, 94),
    ("s008", "徐立国", 75, 69, 82),
    ("s009", "许木", 86, 89, 98),
    ("s010", "遁天", 66, 59, 72)
)
# total = []
# avg = []
# for stu in students:
#     total.append(stu[2] + stu[3] + stu[4])
# for i in total:
#     avg.append(i / 3)
# print("各学生总分为:", total)
# print("各学生平均分为:", avg)
#
# chinese = []
# math = []
# english = []
#
# for stu in students:
#     chinese.append(stu[2])
#     math.append(stu[3])
#     english.append(stu[4])
# print("语文最高分 最低分 平均分分别为: ", max(chinese), min(chinese), sum(chinese) / len(chinese))
# print("数学最高分 最低分 平均分分别为: ", max(math), min(math), sum(math) / len(math))
# print("英语最高分 最低分 平均分分别为: ", max(english), min(english), sum(english) / len(english))
#
# print("优秀学生有:")
# for i in range(len(students)):
#     if avg[i] >= 90:
#         print(students[i][0], students[i][1])

# 1、计算每个学生的总分和平均分并输出
print("学号\t\t姓名\t\t语文\t\t数学\t\t英语\t\t总分\t\t平均分")
# 方法一
# for stu in students:
#     total = stu[2] + stu[3] + stu[4]
#     avg = total / 3
#     print(f"{stu[0]}\t{stu[1]} \t {stu[2]} \t {stu[3]} \t {stu[4]} \t {total} \t {avg:.1f}") # 格式化中:1f 保留一位小数的浮点数

# 方法二 解包
for sid, sname, chinese, math, english in students: # 直接解包
    total = chinese + math + english
    avg = total / 3
    print(f"{sid}\t{sname} \t {chinese} \t {math} \t {english} \t {total} \t {avg:.1f}")

print()

# 2、计算各科的最低分、最高分、平均分并输出
chinese_scores = [stu[2] for stu in students]
math_scores = [stu[3] for stu in students]
english_scores = [stu[4] for stu in students]
print(
    f"语文最低分:{min(chinese_scores)}, 语文最高分:{max(chinese_scores)}, 语文平均分:{sum(chinese_scores) / len(chinese_scores) :.1f}\n"
    f"数学最低分:{min(math_scores)}, 数学最高分:{max(math_scores)}, 数学平均分:{sum(math_scores) / len(math_scores) :.1f}\n"
    f"英语最低分:{min(english_scores)}, 英语最高分:{max(english_scores)}, 英语平均分:{sum(english_scores) / len(english_scores) :.1f}"
)
print()

# 3、查找成绩优秀（平均分大于90）的学生并输出
print("优秀学生名单:")
# 方法一
# for stu in students:
#     total = stu[2] + stu[3] + stu[4]
#     avg = total / 3
#     if avg > 90:
#         print(f"{stu[0]} {stu[1]}")

# 方法二 解包
for sid, sname, chinese, math, english in students: # 直接解包
    total = chinese + math + english
    avg = total / 3
    if avg > 90:
        print(f"{sid} {sname}")