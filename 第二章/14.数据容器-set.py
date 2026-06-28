# 集合 set 无序 不可重复 可修改
# # 定义
# s1 = {5,3,2,6,4,2,6,0,6} # 自动去重
# print(s1)
# print(type(s1))
#
# # 定义空集合
# s2 = set()
# print("s2 is", type(s2))
# s3 = {} # 这个方法定义的是空字典
# print("s3 is", type(s3))

# # 集合的常见方法
# s1 = {100, 200, 300, 400, 500, 600, 700}
# print(s1)
#
# s1.add(50)
# print(s1)
#
# s1.remove(400) # 删除指定元素，不存在则报错
# print(s1)
#
# e = s1.pop() # 随机删除元素并返回
# print(e)
# print(s1)
#
# s1.clear() # 清空集合
# print(s1)
#
# s2 = {"A", "B", "C", "D", "E", "F", "G"}
# s3 = {"E", "F", "G", "H"}
# print(s2.difference(s3)) # difference() 两个集合的差集（只存在于第一个集合）
# print(s2.union(s3)) # union() 求并集
# print(s2.intersection(s3)) # intersection() 求交集

# 案例
# 选修足球学生名单
football_set = {"王林", "曾牛", "徐立国", "遁天", "天运子", "韩立", "厉飞雨", "乌丑", "紫灵"}
# 选修篮球学生名单
basketball_set = {"张铁", "墨居仁","王林", "姜老道", "曾牛", "王蝉", "韩立", "天运子", "李化元", "厉飞雨", "云露"}
# 选修法语学生名单
french_set = {"许木", "王卓", "十三", "虎咆", "姜老道", "天运子",  "红蝶", "厉飞雨", "韩立", "曾牛"}
# 选修艺术学生名单
art_set = { "遁天", "天运子", "韩立", "虎咆", "姜老道", "紫灵"}

# 1. 找出同时选修了法语和艺术的学生
# 方法一 intersection()求交集
fa_set = french_set.intersection(art_set)
print("同时选修了法语和艺术的学生有:", fa_set)

# 方法二 &求交集
fa_set2 = french_set & art_set
print("同时选修了法语和艺术的学生有:", fa_set2)


# 2. 找出同时选修了四门课的学生
all_set = football_set & basketball_set & french_set & art_set
print(f"同时选修了四门课的学生:{all_set}")


# 3. 找出选修了足球但没选修篮球的学生
# 方法一 difference()
f_set = football_set.difference(basketball_set)
print(f"选修了足球但没选修篮球的学生:{f_set}")

# 方法二 -求差集
f_set2 = football_set - basketball_set
print("选修了足球但没选修篮球的学生:", f_set2)

# 方法三 集合推导式 -> 快速构建集合 语法: {要往集合中添加的元素 for s in set (if 条件)}
f_set3 = {s for s in football_set if s not in basketball_set}
print("选修了足球但没选修篮球的学生:", f_set3)


# 4. 统计每一个学生选课的数量
# 4.1 获取学生名单 union() 或者 |运算符
# stu_set = football_set.union(basketball_set).union(art_set).union(french_set)
stu_set = football_set | basketball_set | french_set | art_set
print(stu_set)

# 4.2 获取每一个学生选课数量
all_list = [*football_set, *basketball_set, *french_set, *art_set] # 所有选课情况
for stu in stu_set:
    # count = 0
    # for course_stu in all_list:
    #     if stu == course_stu:
    #         count += 1
    print(f"{stu}选课数量是:{all_list.count(stu)}")