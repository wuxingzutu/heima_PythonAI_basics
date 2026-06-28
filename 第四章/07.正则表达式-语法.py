import re

s1 = "18809090000是我的手机号，188开头的，以00结尾的；我的另一个手机号是15500008888，😊。邮箱为python666@163.com，两个QQ号分别是153998982 和 18809091293"

# 正则表达式

# . 匹配任意字符, 除了\n
print(re.findall(r"188.*", s1)) # * 匹配任意个
print(re.findall(r"188.?", s1)) # ? 匹配0个或者1个
print(re.findall(r"188.+", s1)) # + 匹配1个或者多个

print("======================")
print(re.findall(r"188\d{8}", s1)) # {n} 匹配n个
print(re.findall(r"155\d{6,10}", s1)) # {n,m} 匹配n到m个
print(re.findall(r"155\d{6,}", s1)) # {n,} 匹配n个或者更多

print("=====================")
print(re.findall(r"1[38]\d{8}", s1)) # [38] 匹配3或者8
print(re.findall(r"1[^38]\d{8}", s1)) # [^38] 匹配非3或者8
print(re.findall(r"1[3-9]\d{8}", s1)) # [3-9] 匹配3到9
print(re.findall(r"^1[3-9]\d{9}", s1)) # ^ 匹配字符串开头
print(re.findall(r"1[3-9]\d{9}$", s1)) # $ 匹配字符串结尾

print("======================")
print(re.findall(r"\w+@\w+.\w+", s1)) # \w 匹配任意单词字符(a-z, A-Z, 0-9, _, 其它语言字符等)
print(re.findall(r"\w+@\w+.\w+", s1, re.ASCII)) # 只匹配ASCII码中的字符，不匹配其它语言字符
print(re.findall(r"\W", s1) ) # \W 匹配任意非单词字符

s2 = "现在的时间是2026-02-06 10:05:25, 今天的天气还可以, 气温是28度"
print(re.findall(r"\d{4}-\d{2}-\d{2}", s2))
print(re.findall(r"(\d{4})-(\d{2})-(\d{2})", s2)) # 括号表示分组 封装成元组

