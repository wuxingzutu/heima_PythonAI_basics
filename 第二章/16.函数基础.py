# 函数基础
# 函数必须先定义再调用

# # 函数定义 def
# def out_line():
#     print("-------------------")
#
#
# # 函数调用
# out_line()


# # 函数参数和返回值
# # 函数1 计算圆的面积
# def circle_area(r):
#     return 3.14 * r * r
# area = circle_area(10)
# print(area)
#
# # 函数2 计算长方形面积
# def rectangle_area(l, w):
#     """
#     根据长方形的长度和宽度，计算长方形的面积
#     :param l: 长度
#     :param w: 宽度
#     :return: 长方形的面积
#     """
#     return l * w
# # help(rectangle_area) # 输出函数说明
# area = rectangle_area(20, 10)
# print(area)
#
# # 函数3 计算圆的面积和周长
# def circle_area_length(r): # 可以有多个返回值
#     """
#     根据圆的半径,计算圆的面积和周长
#     :param r: 半径
#     :return: (圆的面积,圆的周长)
#     """
#     return 3.14 * r * r, round(3.14 * 2 * r, 1) # round进行精度控制
# al = circle_area_length(10) # 用一个元组封装多个返回值
# print(al)
# print(type(al))

# # 函数的嵌套调用
# def function_a():
#     print("a ... before")
#     function_b()
#     print("a ... after")
#
# def function_b():
#     print("b ... before")
#     function_c()
#     print("b ... after")
#
# def function_c():
#     print("c ... ")
#
# function_a()

