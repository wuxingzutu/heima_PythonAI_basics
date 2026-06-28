# __all__:可以指定 from... import *导入了哪些功能
__all__ = ['log_separator1', 'log_separator2',
           'log_separator3', 'log_separator4', 'PI', 'NAME']

# 定义常量(不会发生变化的数据)， 建议全大写字母
PI = 3.14
NAME = "www"

def log_separator1():
    print(("- " * 30)) # 输出30次

def log_separator2():
    print(("+ " * 30))

def log_separator3():
    print(("# " * 30))

def log_separator4():
    print(("* " * 30))

# 测试函数
# __name__: Python中的内置变量,表示当前模块的名字
# print(__name__)
if __name__ == '__main__': # 只有在当前模块运行时才执行，被导入到别的模块时不会执行
    log_separator1()


