# 列表操作 有序 可重复 可存不同类型元素

# # 定义
# s = [56, 90, 88, "A", True] # 使用[]括起来 逗号分隔 可以是不同类型的元素
# print(type(s))
# print(s)
#
# # 访问列表元素
# print(s[0]) # 正向索引 左->右从0开始
# print(s[-5]) # 反向索引 右->左从-1开始
#
# print(s[2])
# print(s[-3])
#
# # 修改元素
# s[0] = 1 # 列表可以修改元素
# print(s[0])
#
# # 如果指定的索引超出范围则会报错
# # s[10] = "test" # 越界
#
# # 删除元素
# del s[0] # 删除的元素后面的元素自动补位
# print(s)
# print(s[0])
#
# # for循环遍历列表
# for item in s:
#     print(item)

# # 切片操作 s[开始索引:结束索引:步长] 结果不包含结束元素
# # 默认    s[0:-1:1]
# s = ["A", "B", "C", "D", "E", "F", "G"]
# print(s[0:5:1])
# print(s[:5]) # 与上面相同
# print(s[0:5:2])
# print(s[0:-4])


# list常用方法

s = [1,6,23,9,7,99,2,11,56]
# print(s)
#
# s.append(50) # 在列表后追加元素
# print(s)
#
# s.insert(2,80) # 在索引2的元素前插入80
# print(s)
#
# s.remove(99) # 删除指定元素
# print(s)
#
# a = s.pop(1) # 删除元素,默认删除最后一个
# print(a)
# print(s)
#
# s.sort() # 排序
# print(s)
#
# s.reverse() # 反转
# print(s)


# # 案例一 将用户输入的十个数字存入一个列表中，排序然后输出最小值，最大值，平均值
# num_list = []
# for i in range(10):
#     num = int(input("请输入数字:"))
#     num_list.append(num)
# num_list.sort()
# print("排序后数字列表: ", num_list)
# print(f"最小值:{num_list[0]}") # min()
# print(f"最大值:{num_list[-1]}") # max()
# print(f"平均值:{sum(num_list) / len(num_list)}") # sum()求和, len()求长度

# # 案例二 合并两个列表并去重
# num_list1 = [19, 23, 54, 64, 875, 20, 109, 232, 123, 54]
# num_list2 = [55, 80, 72, 35, 60, 123, 54, 29, 91]

# 合并列表1
# for num in num_list2:
#     num_list1.append(num)

# # 合并列表2
# # 解包(*): 将列表这一容器解开成独立的元素
# # 组包
# num_list = [*num_list1, *num_list2] # '*'解包num_list1和num_list2

# # 合并列表3
# num_list = num_list1 + num_list2
#
# print("合并后的列表", num_list)
#
# # 去重
# new_list = [] # 目标列表
# for num in num_list:
#     if num not in new_list: # in在  not in不在
#         new_list.append(num)
# print("去重后: ", new_list)


# 案例三 生成1-20的平方列表 -->range(1,21)

# # 方法一
# num_list = []
# for num in range(1,21):
#     num_list.append(num ** 2)
# print(num_list)

# # 方法二: 列表推导式--->按照一定规则快速生成列表 语法[要插入的值 for i in 序列/列表 (if 条件)]
# num_list = [num ** 2 for num in range(1, 21)]  # 将num**2直接插入
# print(num_list)


# # 案例四 从一个列表中提取所有偶数,平方后组成新的列表
# # 列表推导式
# num_list = [12, 32, 45, 77, 80, 92, 33, 57, 97, 98, 110, 111, 122]
# new_list = [num ** 2  for num in num_list if num % 2 == 0]
# print(new_list)

# test1
list1 = ["M", "A", "C", "E", "F", "G", "H","L","N","I","J","K","O"]
list2 = ["X","Z","T","Y","D","E","F","G"]
list3 = ["W","A","S","D"]
new_list = list1 + list2 + list3
ans_list = []
for item in new_list:
    if item not in ans_list:
        ans_list.append(item)
ans_list.sort()
print(ans_list)
