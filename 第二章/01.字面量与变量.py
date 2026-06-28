# #字面量的写法
# print(100) # 整数
# print(3.14) # 浮点数
# print(True) # 布尔
# print("字面量") # 字符串
# print("=========")
# print(None) # 空值
#
# print(True + 1)
# print(False - 1)

#变量
# num = 1114.1
# print(num)
#
# num += 10
# print(num)
#
# num = "OK" #python是动态类型语言，一个变量可以存放不同类型的数据，但建议只存放一种类型数据
# print(num)

# base = 20.7 # 基础播放量
# increase = 50 # 每个月新增播放量
#一次性定义多个变量
# base,increase = 20.7,50
# print("未来第一个月播放量: ", base + increase) # print输出多项数据用逗号分隔
# print("未来第二个月播放量: ", base + increase*2) # print输出多项数据用逗号分隔

#交换a b变量的值
a,b = 10,20
c = a
a = b
b = c
print(a, b)
#交换a b c变量的值,变成c,a,b
a,b,c = 10,20,30
temp = a
a = b
b = temp #a,b互换 变成b,a,c
temp = a
a = c
c = temp #a,c互换 变成c,b,a
print(a, b, c)

