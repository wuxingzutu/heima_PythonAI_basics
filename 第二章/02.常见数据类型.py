# #常见数据类型
# #type()查看数据类型
# print("Hello")
# print(type("Hello"))
# print(type(10))
# print(type(3.14))
# print(type(True))
# print(type(None))
# num = -10
# print(type(num))
# #isinstance()检查数据是否符合某一类型
# print(isinstance(3.14, float))
# print(isinstance(num, float))
# print(isinstance(num, int))
#
# print("=============")
# #字符串的三种定义方式
# s1 = "Hello" # 双引号
# s2 = 'Python' # 单引号
# s3 = """
# Hello:
#     第一行
#     第二行
# """ # 三个引号可以定义多行字符串
# print(s1)
# print(s2)
# print(s3) # 将多行内容原封不动地输出
# print(type(s1))
# print(type(s2))
# print(type(s3))
# # 使用转义字符定义字符串 It's very good
# msg = 'It\'s very go\nod' # 转义字符\'表示单引号,\n表示换行
# print(msg)
# # 字符串拼接
# s1 = "人生苦短" "我用Python" # ①自动拼接
# print(s1)
#
# # msg1 = "人生苦短"
# # msg2 = "我用Python"
# # print((msg1 + "," + msg2)) # ②加号拼接，只能拼接字符串
#
# name = "scd"
# age = 26
# pro = "cs"
# hobby = "game"
# print("大家好，我是" + name + "今年" + str(age) + "岁，专业是" + pro + "，爱好是" + hobby) # str()将26转为字符串
#
# #字符串格式化① -->使用 %s 占位符
# print("大家好，我是%s今年%s岁，专业是%s，爱好是%s" % (name,age,pro,hobby)) # 自动将age转为字符串类型，后面用%变量表示前面代表的值。多个变量用括号括起来
#
# #⭐字符串格式化② -->f"{变量/表达式}" f标识后面字符串格式化
# print(f"大家好，我是{name}今年{age}岁，专业是{pro}，爱好是{hobby}")
