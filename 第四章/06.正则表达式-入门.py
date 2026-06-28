import re

s1 = "18809090000是我的手机号，你记住了吗？我的另一个手机号是18800008888，两个QQ号分别是153998982 和 18809091293821，你记住了吗？"
s2 = "我的手机号是18809090000，你记住了吗？我的另一个手机号是18800008888，两个QQ号分别是153998992 和 18809091293821，你记住了吗？"

# match - 从字符串开头开始匹配 匹配第一个 返回Match对象
result = re.match(r"1[3-9]\d{9}", s1) # r表示后面'\'不是转义字符
print(type(result))
print(result.group())
print(result.span()) # (0, 11)匹配项的索引
print(result.start()) # 匹配项的开始索引
print(result.end()) # 匹配项的结束索引
result2 = re.match(r"1[3-9]\d{9}", s2) # 匹配失败,返回 None
print(result2)

# search - 从字符串任意位置开始匹配 匹配第一个 返回Match对象
result3 = re.search(r"1[3-9]\d{9}", s1)
print(type(result3))
print(result3.group())
print(result3.span())
print(result3.start())
print(result3.end())
result4 = re.search(r"1[3-9]\d{9}", s2)
print(result4.group())


# findall - 从字符串任意位置开始匹配 匹配所有 返回列表
result5 = re.findall(r"1[3-9]\d{9}", s1)
print(result5)