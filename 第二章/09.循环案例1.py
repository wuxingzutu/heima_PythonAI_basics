"""
用户登录
登录失败则一直循环
break 跳出循环
continue 中断本次循环进行下一轮循环
"""

# while True:
#     account = input("请输入用户名:")
#     password = input("请输入密码:")
#     if account == "" or password == "":
#         print("输入有空，请重新输入")
#         continue
#     if (account == "admin" and password == "666888") or (account == "zhangsan" and password == "123456") or (account == "abc" and password == "123"):
#         print("登录成功")
#         break
#     else:
#         print("登录失败")

# 新增条件，只有5次输入错误的机会
# wrong = 0
# while True:
#     account = input("请输入用户名:")
#     password = input("请输入密码:")
#     if account == "" or password == "":
#         print("输入有空，请重新输入")
#         continue
#     if (account == "admin" and password == "666888") or (account == "zhangsan" and password == "123456") or (account == "abc" and password == "123"):
#         print("登录成功")
#         break
#     else:
#         if wrong == 4:
#             print("登录失败次数过多")
#             break
#         else:
#             wrong += 1
#             print(f"登录失败,您还有{5 - wrong}次机会")

wrong = 0
while wrong < 5:
    account = input("请输入用户名:")
    password = input("请输入密码:")
    if account == "" or password == "":
        print("输入有空，请重新输入")
        continue
    if (account == "admin" and password == "666888") or (account == "zhangsan" and password == "123456") or (account == "abc" and password == "123"):
        print("登录成功")
        break
    else:
        wrong += 1
        print(f"登录失败,您还有{5 - wrong}次机会")
else:
    print("登录失败次数过多") # while循环正常结束(wrong == 5)，没有被break跳出，则执行else

