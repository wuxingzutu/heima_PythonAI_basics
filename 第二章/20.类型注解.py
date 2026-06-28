# # 类型注解 -> 提示变量，参数 返回值的数据类型(不会强制约束，只提示)
# # 变量定义 - 未指定类型注解 -> 自动类型推断
# a = 100
# score = 98.5
# learn = "Python"
#
# names = ["A", "B"]
# phone = {"1234546", "43124144"}
# names.append(100) # 提示应为str,但不会报错
# print(names)
#
# # 变量定义 - 指定类型注释
# a1: int = 100
# score1: float = 98.5
# speed: int|float = 1.1 # 多种类型用|连接
# learn1: str = "Python"
# names1: list[str] = ["A", "B"]
# names1.append(100) # 提示应为str,但不会报错
# print(names1)
# options: dict[str, int] = {"p1": 1, "p2": 2}
# goods: tuple[str, float, int] = ("手机", 4999.0, 2)
# test1: set[str] = {"a", "b", "c"}
# test2: tuple[str, str] = ("a", "b", "c") # tuple不可修改，前面提示几个变量后面就建议几个变量
# print(goods)
import math


# 函数类型注释
def circle_area(r = 10.0): # 设置默认值时会自动类型推断
    return 3.14 * (r ** 2)
def circle_area_length(r: int) -> tuple[float, float]: # 指定参数类型和返回值类型
    return 3.14 * (r ** 2), 3.14 * r * 2

