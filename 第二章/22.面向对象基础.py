# # 定义类 -> 不建议创建对象后再为对象添加属性
# class Car:
#     pass
#
# # 创建对象
# c1 = Car()
#
# # 动态为对象添加属性
# c1.color = 'red'
# c1.brand = 'BMW'
# c1.name = 'X5'
# c1.price = 500000
#
# # 将对象中所有属性以字典的形式输出
# print(c1.__dict__) # __dict__是特殊变量
# print(c1.brand)


# # 定义类 大驼峰命名法
# class Car:
#     # 初始化方法__init__(self,参数列表),在对象创建时自动调用,self代表当前创建的实例对象
#     def __init__(self, c_color, c_brand, c_name, c_price):
#         self.color = c_color
#         self.brand = c_brand
#         self.name = c_name
#         self.price = c_price
#         print("对象初始化完毕")
#
# # 创建对象
# c1 = Car("red", "BMW", "X5", 500000)
# print(c1.__dict__)
#
# c2 = Car("black", "BMW", "X7", 700000)
# print(c2.__dict__)


# # 类的实例方法
# class Car:
#     # 初始化方法__init__(self,参数列表),在对象创建时自动调用,self代表当前创建的实例对象
#     def __init__(self, c_color, c_brand, c_name, c_price):
#         self.color = c_color
#         self.brand = c_brand
#         self.name = c_name
#         self.price = c_price
#         print("对象初始化完毕")
#
#     # 定义实例方法
#     def running(self):
#         print(f"{self.brand} {self.name}正在行驶中")
#
#     def total_cost(self, discount, rate):
#         """
#         计算购车总费用
#         :param discount: 折扣
#         :param rate: 税率
#         :return: 总费用
#         """
#         total_cost = self.price * discount + rate * self.price
#         return total_cost
#
# c1 = Car("red", "BMW", "X5", 500000)
# c1.running()
# total_cost = c1.total_cost(discount=0.8, rate=0.1)
# print("提车总费用为: ",total_cost)

# # 类的魔法方法
# class Car:
#     # 魔法方法是类似__xx__()的特殊方法,程序在运行时自动调用
#     # 初始化方法__init__(self,参数列表),在对象创建时自动调用,self代表当前创建的实例对象
#     def __init__(self, c_color, c_brand, c_name, c_price):
#         self.color = c_color
#         self.brand = c_brand
#         self.name = c_name
#         self.price = c_price
#         print("对象初始化完毕")
#
#     # 定义魔法方法
#     def __str__(self): # 转字符串
#         return f"{self.color} {self.brand} {self.name} {self.price}"
#
#     def __lt__(self, other): # less than
#         return self.price < other.price
#
#     def __eq__(self, other): # equal
#         return self.name == other.name and self.price == other.price and self.brand == other.brand and self.color == other.color
#
#     # 定义实例方法
#     def running(self):
#         print(f"{self.brand} {self.name}正在行驶中")
#
#     def total_cost(self, discount, rate):
#         """
#         计算购车总费用
#         :param discount: 折扣
#         :param rate: 税率
#         :return: 总费用
#         """
#         total_cost = self.price * discount + rate * self.price
#         return total_cost
#
# c1 = Car("red", "BMW", "X5", 500000)
# c2 = Car("red", "BMW", "X5", 500000)
#
# print(c1)
# print(c1 == c2)
# print(c1 < c2)


# 类属性和实例属性
class Car:
    # 类属性(所有实例对象共享)
    wheel = 4 # 轮胎数
    tax_rate = 0.1 # 购置税
    def __init__(self, c_color, c_brand, c_name, _c_price):
        # 实例属性
        self.c_color = c_color
        self.c_brand = c_brand
        self.c_name = c_name
        self._c_price = _c_price
        self.wheel = 2

c1 = Car("red", "BMW", "X1", 400000)
print(c1.c_brand)
print(c1.tax_rate)
print(Car.tax_rate)# 类属性也可以通过类名.属性名访问
print(c1.wheel) # 优先查找实例属性, 再查找类属性