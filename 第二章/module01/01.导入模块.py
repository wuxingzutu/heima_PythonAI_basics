# # 模块就是一个.py文件, 可以提高代码的复用性
# # 模块导入方法
#
# # 1. 导入模块 -> 调用方式: 模块名.功能名 / 别名.功能名
# # import random # 导入多个模块用,分隔
# import random as rd
#
# for i in range(100):
#     # print(random.randint(1, 100))
#     print(rd.randint(1, 100))


# 2. 导入模块中的功能 -> 调用方式 功能名 / 别名
from random import randint  # 导入多个功能用,分隔
from random import randint as rd
from random import *

for i in range(100):
    print(randint(1, 100))