# # 异常处理
# try:
#    ...
# except Exception (as e):
#    ...
# (finally:)
#
# try:
#     print("= = = = = = = = = =")
#     # print(my_name) # 异常 NameError
#     # print(1 / 0) # 异常 ZeroDivisionError
#     # print("ABC"[5]) # 异常 IndexError
#     print("ABC".test) # 异常 AttributeError
#     print("= = = = = = = = = =")
# except NameError as e: # 捕获的是NameError类型的异常
#     print("程序出错,请联系管理员。异常信息:", e)
# except ZeroDivisionError as e:
#     print("程序出错,请联系管理员。异常信息:", e)
# except IndexError as e:
#     print("程序出错,请联系管理员。异常信息:", e)
# except Exception as e: # 捕获所有类型的异常
#     print("程序出错,请联系管理员。异常信息:", e)
# finally: # 可有可无,不论程序是否出现错误都会运行，常用来程序收尾工作
#     print("资源释放 ~")


# 异常传递
def fun1():
    print("fun1 ... running ...")
    fun2()

def fun2():
    print("fun2 ... running ...")
    fun3()

def fun3():
    print("fun3 ... running ...")
    print(my_color)

# 在主程序捕获所有异常
if __name__ == '__main__':
    try:
        fun1()
    except Exception as e:
        print("程序出错, 错误信息: ", e)