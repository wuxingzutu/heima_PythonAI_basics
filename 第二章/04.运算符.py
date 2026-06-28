# 算术运算符
# print(f"10 + 3 = ", 10 + 3) # 加
# print(f"10 - 3 = ", 10 - 3) # 减
# print(f"10 * 3 = ", 10 * 3) # 乘
# print(f"10 / 3 = ", 10 / 3) # 除
# print(f"10 // 3 = ", 10 // 3) # 整除
# print(f"10 % 3 = ", 10 % 3) # 取余
# print(f"10 ** 3 = ", 10 ** 3) # 幂
#
# # 算术运算符优先级 --> ** > * / // % > + -
# print("0.1 + 10 / 4**2 = ", 0.1 + 10 / 4**2)

# 输出x+y和x-y
# x = input("请输入x:")
# y = input("请输入y:")
# print("x + y = ", int(x) + int(y))
# print("x - y = ", int(x) - int(y))
# x = float(input("请输入x:"))
# y = float(input("请输入y:"))
# print("x + y = ", x + y)
# print("x - y = ", x - y)

#计算三个数平均值
# a= float(input("请输入数字1: "))
# b= float(input("请输入数字2: "))
# c= float(input("请输入数字3: "))
# print("平均值为" ,(a + b + c) / 3)
#
# # 计算梯形面积
# top = float(input("请输入梯形的上底:"))
# bottom = float(input("请输入梯形的下底:"))
# height = float(input("请输入梯形的高:"))
# print("梯形的面积为", (top + bottom) * height /2)
# # 计算圆的周长
# r = float(input("请输入圆的半径"))
# print(f"圆的周长为{2 * r}Π",)
# print(f"圆的面积为{r ** 2}Π",)
# # 计算BMI
# height  = float(input("请输入身高:"))
# weight  = float(input("请输入体重:"))
# print("您的BMI为", weight / (height * height))

#赋值运算符
# num = 25
# print("num =", num)
# num += 10
# print("num =", num)
# num -= 10
# print("num =", num)
# num *= 10
# print("num =", num)
# num /= 10
# print("num =", num)
# num //= 10
# print("num =", num)
# num %= 10
# print("num =", num)
# num **= 10
# print("num =", num)

#比较运算符
# a = 10
# b = 20
# print(a == b)
# print(a != b)
# print(a > b)
# print(a < b)
# print(a >= b)
# print(a <= b)

# # 判断是否为偶数
# a = int(input("请输入:"))
# print(a % 2 == 0)

#逻辑运算符 and or not
num = int(input("请输入一个整数:"))
print(f"{num}在10-20之间:", num >= 10 and num <= 20) # 判断num是否在10到20之间
print(f"{num}不在10-20之间:", num < 10 or num > 20) # 判断num是否不在10到20之间
