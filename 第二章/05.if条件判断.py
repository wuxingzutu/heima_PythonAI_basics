# if条件判断
# score = 70
# if score > 680: # 不需要括号
#     print("欢迎来清华读书") # 通过缩进表示代码的归属
#     print("也恭喜你即将进入精彩的大学生活")
# print("===============")

# #判断用户名和密码是否正确
# ok_account = "1888888"
# ok_password = "666888"
#
# #1. 接收用户输入的账号和密码
# account = input("请输入账号:")
# password = input("请输入密码:")

# #2. 判断是否正确，如果都正确则登录成功
# if account == ok_account and password == ok_password:
#     print("验证成功")

# #3. 如果用错误提示错误信息
# if account != ok_account or password != ok_password:
#     print("登录失败")

# #if-else
# if account == ok_account and password == ok_password:
#     print("登录成功")
# else:
#     print("登录失败")

# #判断是否为闰年
# year = int(input("请输入年份"))
# if (year % 100 !=0 and year % 4 ==0) or year % 400 ==0:
#     print(f"{year}是闰年")
# else:
#     print(f"{year}不是闰年")

# #一 判断是奇数还是偶数
# num = int(input("请输入数字"))
# if num % 2 == 0:
#     print(f"{num}是偶数")
# else:
#     print(f"{num}是奇数")
#
# #二 判断用户是否成年
# age = int(input("请输入年龄:"))
# if age >= 18:
#     print("成年")
# else:
#     print("未成年")
# #三 判断是不是正数
# num = int(input("请输入数字"))
# if num > 0:
#     print(f"{num}是正数")
# else:
#     print(f"{num}不是正数")
#
# #四 判断是否及格
# score = int(input("请输入成绩:"))
# if score >= 60:
#     print("及格")
# else:
#     print("不及格")

# if-elif-else
# # 判断一个属是正数负数还是0
# num = int(input("请输入数字:"))
# if num > 0:
#     print(f"{num}是正数")
# elif num == 0:
#     print("0")
# else:
#     print(f"{num}是负数")


# # 判断用户名和密码是否正确 -- admin/666888  root/547527  zhangsan/123456
# account = input("请输入用户名:")
# password = input("请输入密码:")
#
# if account == "admin" and password == "666888":
#     print("登录成功")
# elif account == "root" and password == "547527":
#     print("登录成功")
# elif account == "zhangsan" and password == "123456":
#     print("登录成功")
# else:
#     print("登录失败")


# # 判断成绩等级
# score = int(input("请输入成绩:"))
# if score >= 85:
#     print("优秀")
# elif score >= 60 and score <= 85:
#     print("及格")
# else:
#     print("不及格")


# # 购物车折扣计算
# total = int(input("请输入商品总额:"))
# if total >= 500:
#     print("八折")
# elif total >= 300 and total < 500:
#     print("九折")
# elif total >= 100 and total < 300:
#     print("九五折")
# else:
#     print("无折扣")

# """
# 多行注释
# 判断三个边能组成哪种三角形
# if语句嵌套
# """
# # 1. 接受三个边的边长
# a = int(input("请输入第一个边的边长:"))
# b = int(input("请输入第二个边的边长:"))
# c = int(input("请输入第三个边的边长:"))
#
# # 2.判断三角形的类型 - pass在python中是空语句，起到一个语法占位作用
# if a + b > c and b + c > a and c + a > b:
#     if a == b == c:
#         print("等边三角形")
#     elif a == b or b == c or a == c:
#         print("等腰三角形")
#     else:
#         print("普通三角形")
# else:
#     print("不能构成三角形")

# 电费计算

electricity = int(input("请输入用电量:"))
if electricity < 2880:
    print(f"电费为{electricity * 0.4883}")
elif electricity >= 2880 and electricity <= 4800:
    print("电费为", electricity * 0.5383)
else:
    print("电费为", electricity * 0.7883)
