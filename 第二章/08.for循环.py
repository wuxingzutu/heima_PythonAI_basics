# for 元素 in 数据集
#   处理元素
# for循环用来遍历数据集或已知数据的遍历

# 遍历字符串
# msg = "hello world"
# for i in msg:
#     print(i)

# range(start,end,step) start开始(默认是0)，end结束(不包括end),step步长
# 计算1-100之间所有奇数之和
# sum = 0
#
# # for i in range (1,101):
# #     if i % 2 == 1:
# #        sum += i
#
# for i in range(1,101,2):
#     sum += i
#
# print(f"1 - 100之间所有奇数之和为:{sum}")

# # 计算 100-500之间所有3的倍数的数字之和
# sum = 0
# for i in range(102,501,3):
#     sum += i
# print(sum)

# """
# 打印长为m，宽为n的星号长方形
# """
# m = int(input("请输入长度:"))
# n = int(input("请输入宽度:"))
# for i in range(n): # 控制行
#     for j in range(m): # 控制列
#         print("*",end=" ") #end指定打印后以什么字符结束，默认是换行符\n
#     print()

# # 九九乘法表
# for i in range(1,10): # 外层循环
#     for j in range(1,i+1): # 内层循环
#         print(f"{j} x {i} = {i * j}", end="\t")
#     print()

# # 等腰直角三角形
#
# n = int(input("请输入边长:"))
# for i in range(n):
#     for j in range(1,i+2):
#         print("*",end=" ")
#     print()

# # 打印数字金字塔
#
# n = int(input("输入层数"))
# for i in range(1,n+1):
#     for j in range(1,i + 1):
#         print(j,end=" ")
#     print()

# 打印国际象棋

n = int(input("输入层数:"))
for i in range(1, n + 1):
    for j in range(1, n + 1):
       if(i + j) % 2 == 0:
           print("■", end="\t")
       else:
           print("□", end="\t")
    print()