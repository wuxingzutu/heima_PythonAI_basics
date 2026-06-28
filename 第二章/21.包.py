# # 1.导入模块
# import utils.my_fun
# utils.my_fun.log_separator1()
# utils.my_fun.log_separator2()
#
# from utils import my_fun
# my_fun.log_separator1()
# my_fun.log_separator2()

# # 如果用import * 导入包下模块，需要在__init__.py中添加__all__
# from utils import *
# my_fun.log_separator1()
# my_fun.log_separator2()
# print(my_var.PI)


# 2. 导入功能
from utils.my_fun import log_separator1, log_separator2
# 绝对路径查找模块, 从项目的根目录下查找
from 第二章.utils.my_fun import log_separator1, log_separator2
