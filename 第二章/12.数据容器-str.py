# 字符串 基础操作 -> 不可变 有序 可迭代
# s = "Hello-Python"
#
# print(s[4]) # 正向索引 从0开始
# print(s[-8]) # 反向索引 从-1开始
#
# # s[4] = "x" # 字符串不能修改元素
# # print(s)
#
# for item in s: # 可迭代
#     print(item)
#
# # 字符串切片 s[开始索引:结束索引:步长] 结果不包含结束元素
# print(s[0:5:1])
# print(s[:5]) # Hello
# print(s[6:]) # Python
# print(s[0:5:2]) # 步长为正数-> 从前往后截取
# print(s[-1:-7:-1]) # 步长为负数-> 从后往前截取
# print(s[::-1]) # (反转字符串)

# 字符串常用方法
#
s = "   Hello-Python-Hello-World  "
# index = s.find("-") # find()返回指定字符第一次出现的位置
# print(index)
#
# num_o = s.count("o") # count()返回指定字符串出现的次数
# print(num_o)
#
# up_s = s.upper() # upper()返回大写后的字符串，不改变原字符串
# print(up_s)
#
# low_s = s.lower() # lower()返回小写后的字符串，不改变原字符串
# print(low_s)
#
# slist = s.split("-") #split()以指定字符切割字符串，返回一个列表
# print(slist)
#
# sr = s.replace("-","_") # replace()替换字符串，不改变原字符串
# print(sr)
#
# print(s.startswith("   Hello"))
# print(s.endswith("Python"))
#
# ss = s.strip() #strip()返回去除字符串两边的字符后的字符串，默认去除空格
# ss2 = s.strip(" Hd") #参数为字符的集合，表示去除开头和结尾的空格、"d"、"H"
# print(ss)
#
# print(s) # 原字符串不变

# 案例一 验证邮箱格式是否正确(包含一个"@"和至少一个".")

# mail = input("请输入邮箱")

# # 方法一
# if mail.count("@") == 1 and mail.count(".") > 0:
#     print(f"{mail}是合法的邮箱地址")
# else:
#     print(f"{mail}是非法的邮箱地址")

# # 方法二 in 运算符 ->判断子串是否在字符串中
# if mail.count("@") == 1 and "." in mail:
#     print(f"{mail}是合法的邮箱地址")
# else:
#     print(f"{mail}是非法的邮箱地址")

# # 练习一 输入一个字符串，判断是否为回文（两边对称）
# s = input("请输入字符串")
# sr = s[::-1] # 字符串没有reverse()方法
# if sr == s:
#     print(f"\"{s}\"是回文")
# else:
#     print(f"\"{s}\"不是回文")


# 练习二 将用户输入的10个字符串，反转后全部转换为大写，记录在列表中，遍历输出列表
list = []
for i in range(10):
    s = input("请输入字符串")
    up_s = s.upper()
    list.append(up_s[::-1])
for e in list:
    print(e)