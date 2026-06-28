# # 函数->变量的作用域
#
# num = 10  # 全局变量num
#
#
# def circle_area(radius):
#     pi = 3.14 # 局部变量
#     area = pi * (radius ** 2) # 局部变量
#     # 默认情况下全局变量在函数内只能访问，不能修改
#     global num # 声明num为全局变量，函数中能够直接修改
#     num = 1000
#     print("num = ", num)
#     return area
#
# # print("pi = ", pi) # 局部变量只能在函数内访问
#
# c_area = circle_area(num)
# print(c_area)
#
# print("num = ", num)


# # 函数->传参方式
# # 定义函数
# def reg_stu(name, age, gender, city):
#     print(f"注册成功,姓名:{name}年龄:{age}性别:{gender}城市:{city}")
#     return {"name":name, "age":age, "gender":gender, "city":city}
#
# # 传参方式一 位置参数->简洁， 可读性差易出错
# stu1 = reg_stu("张三", 18, "男", "北京")
# print(stu1)
#
# # 传参方式二 关键字参数->代码繁琐，可读性强易于维护
# stu2 = reg_stu(age=20, name="王林", city="北京", gender="男")
# print(stu2)
#
# # 传参方式三 位置参数+关键字参数 ->使用时位置参数在前，关键字参数在后
# stu3 = reg_stu("王舞", 22, city="上海", gender="女")
# print(stu3)


# # 函数->默认参数(缺省参数)
# def reg_stu(name, age, gender, city = "北京"): # 默认参数必须放在非默认参数的后面
#     print(f"注册成功,姓名: {name} 年龄: {age} 性别: {gender} 城市: {city}")
#     return {"name":name, "age":age, "gender":gender, "city":city}
#
# stu1 = reg_stu("王五", 20, "男") # city默认为北京
# print(stu1)
# stu2 = reg_stu("李沐婉", 18, "女", "深圳") # 修改city
# print(stu2)


# # 函数->不定长参数
#
# # 1.位置参数传递 *args ->元组
# # 根据传入的一批数据，计算数据的最小值，最大值，平均值
# def calc_data(*args): # 默认使用args
#     min_data = min(args)
#     max_data = max(args)
#     avg_data = sum(args)/len(args)
#     return min_data, max_data, avg_data
#
# print(calc_data(5, 7, 2, 6, 4, 1, 9, 6))

# 2.关键字传递 **kwargs ->字典
def calc_data(*args, **kwargs):
    """
    返回一批数据的最小值,最大值,平均值
    :param args: 不定长位置参数
    :param kwargs: 不定长关键字参数
        round:保留小数位数
        print:是否打印输出
    :return:最小值,最大值,平均值
    """
    min_data = min(args)
    max_data = max(args)
    avg_data = sum(args) / len(args)
    print(kwargs)
    if kwargs.get('round') is not None:
        avg_data = round(avg_data, kwargs.get('round'))
    if kwargs.get('print'):
        print("函数内:", min_data, max_data, avg_data)
    return min_data, max_data, avg_data

print(calc_data(3,4,6,3,6,2,5, round=3, print=True))