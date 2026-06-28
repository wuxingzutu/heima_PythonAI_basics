# # 将函数当作参数传递
# # 加
# def add(x,y):
#     return x+y
# # 减
# def sub(x,y):
#     return x-y
# # 乘
# def mul(x,y):
#     return x*y
# # 除
# def div(x,y):
#     return x/y
#
# def calc(x,y,oper): # 函数作为参数传递
#     return oper(x,y)
#
#
# print(calc(2, 3, add))
# print(calc(2, 3, sub))
# print(calc(2, 3, mul))


# 匿名函数 -> 作为高阶函数的参数
# lamber 参数列表 : 函数体
# 1.输出分隔符
# def out_line(): # 命名函数
#     print("-----------------------")

# # 匿名函数没有函数名，必须赋值给一个变量
# out_line = lambda: print("------------------")
# out_line()
#
# # 2.两数相加
# # def add(a, b):
# #     return a + b
#
# # 函数体只能有一行，自动返回不需要return
# add = lambda a, b: a + b
# print(add(1, 2))
#
# # 3. 将列表中字符串按照字符个数排序
# data_list = ["C++", "Java", "Python", "C", "Rust", "PHP", "JavaScript"]
# print(data_list)
# data_list.sort(key=lambda item: len(item)) # 匿名函数典型应用
# print(data_list)


# # 案例一 计算n的阶乘
# # 递归调用 -> 层层递进 逐层回归
# def factorial(n):
#     if n == 1:
#         return 1
#     return n * factorial(n-1)
#
# print(factorial(-2))
#

"""
案例二 定义一个用于根据传入的一批商品信息、优惠、运费信息计算订单总金额
具体规则如下:
    1.优惠券需要商品金额满5000才可使用，且优惠券金额不能超过总价
    2.积分抵扣需要商品金额满5000才可使用，100积分抵扣1元。
"""
def calc_order_cost(*args: tuple[str, float, int], coupon = 0, score = 0, express = 0): # 为后面几个参数设置默认值，防止调用函数时因少输入参数而报错
    """
    根据传入的一批商品信息、优惠、运费信息计算订单总金额
    :param args: 商品信息(商品名 价格 数量) -> ("鼠标", 188, 2)
    :param coupon: 优惠券
    :param score: 积分
    :param express: 运费
    :return: 订单总金额
    """
    # 订单总金额 = 商品总金额 - 优惠券 - 积分抵扣 + 运费
    total = 0 # 总金额
    for name, price, num in args:
        total += price * num
    # 扣除优惠券
    if total >= 5000 and total - coupon >= 0:
        total -= coupon
    # 扣除积分
    if total >= 5000 and total - score // 100 >= 0:
        total -= score // 100
    # 运费
    total += express
    return total

print(calc_order_cost(("a",188,2), ("b", 999, 3), ("c", 1999, 1), coupon=300, score=4200, express=12))