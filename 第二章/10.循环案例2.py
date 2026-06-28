"""
猜数字游戏
random 模块
"""
# import random
# random_num = random.randint(1, 100) # 生成一个1-100之间的随机数，包括1和100
# while True:
#     user_num = int(input("猜一个数:"))
#     if user_num == random_num:
#         print("猜对了")
#         break
#     elif user_num > random_num:
#         print("猜大了")
#     else:
#         print("猜小了")


# # 1- 1000之间所有5的倍数的和
# sum = 0
# for i in range(1, 1001):
#     if i % 5 ==0:
#         sum += i
# print(sum)

# 统计字符串里有多少个a和k
a = 0
k = 0
str = "cnhvasknmfaouhauowdnjikcvasizomcaomjaacjmwseihuvckmwikacn"
for i in str:
    if i == "a":
        a += 1
    elif i == "k":
        k += 1
print(f"a的数量是{a},k的数量是{k}")