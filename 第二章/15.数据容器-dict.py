# 字典 dict 键值对 key:value 可修改
# 键不能重复
# value可以为任何数据类型 key必须为不可变类型
from operator import index
from unittest import case

# # 定义
# # 空字典
# empty_dict = {}
# empty_dict2 = dict()
#
# dict1 = {"王林" : 670, "李沐婉" : 608, "许立国" : 688} # key不能重复 如果重复前面的value会被覆盖
# print(dict1)
# print(type(dict1))
#
# dict2 = {0 : 670, 1 : 608, 2 : 688}
# print(dict2)
#
# dict3 = {0 : 670, 1 : 608, (1,2) : 688}
# # dict4 = {0 : 670, 1 : 608, [1,2] : 688} # 列表为可变类型，不能当作key
#
# print(dict1["李沐婉"]) # 获取值
# dict1["李沐婉"] = 688 # 修改值
# print(dict1)

# # 字典常见操作
# dict = {"王林" : 670, "李沐婉" : 608, "许立国" : 688, "韩立" : 688}
# print(dict)
#
# # 添加
# dict["涛哥"] = 550
# print(dict)
#
# # 修改
# dict["涛哥"] = 660
# print(dict)
#
# # 查询
# print(dict["涛哥"])
# print(dict.get("涛哥"))
# print(dict.keys()) # 获取所有key
# print(dict.values()) # 获取所有value
# print(dict.items()) # 获取所有键值对key:value
#
# # 删除
# e = dict.pop("涛哥") #删除并返回value
# print(e)
# print(dict)
#
# del dict["韩立"] #删除
# print(dict)
#
# # 遍历
# for key in dict.keys():
#     print(f"{key} : {dict[key]}")
#
# for item in dict.items(): # item是一个元组
#     print(f"{item[0]} : {item[1]}")
# for k, v in dict.items(): # 解包
#     print(f"{k} : {v}")


# 案例 购物车
# print("#####购物车######\n"
#       "  1.添加购物车\n"
#       "  2.修改购物车\n"
#       "  3.删除购物车\n"
#       "  4.查询购物车\n"
#       "  5.退出购物车\n"
#       "################")
# shopping_cart = {}
# while True:
#     mode = int(input("请输入所需功能"))
#     match mode:
#         case 1:
#             name = input("请输入添加商品名称")
#             price = float(input("请输入商品价格"))
#             num = int(input("请输入商品数量"))
#             shopping_cart[name] = [price, num]
#         case 2:
#             name = input("请输入需要修改商品名称")
#             if name not in shopping_cart.keys():
#                 print("查询不到该商品")
#             else:
#                 price = float(input("请输入新的价格"))
#                 num = int(input("请输入新的数量"))
#                 shopping_cart[name] = [price, num]
#         case 3:
#             name = input("请输入删除商品名称")
#             if name not in shopping_cart.keys():
#                 print("查询不到该商品")
#             else:
#                 del(shopping_cart[name])
#         case 4:
#             print("商品名称\t\t价格\t\t数量")
#             for item in shopping_cart.items():
#                 print(f"{item[0]:<4}\t\t{item[1][0]}\t\t{item[1][1]}")
#         case 5:
#             break
#         case _:
#             print("输入有误，请重新输入")

# # {shopping_name : {"price" : goods_price, "num" : shopping_num}}
# shopping_cart = {}
# print("欢迎使用购物车管理系统")
# menu = """
# ############购物车系统############
# #          1.添加购物车          #
# #          2.修改购物车          #
# #          3.删除购物车          #
# #          4.查询购物车          #
# #          5.退出购物车          #
# ################################
# """
# print(menu)
# while True:
#     mode = input("请选择需要执行的操作:1-5")
#     match mode:
#         case "1":
#             goods_name = input("请输入商品名称")
#             goods_price = float(input("请输入商品价格"))
#             goods_num = int(input("请输入商品数量"))
#             if goods_name not in shopping_cart:
#                 shopping_cart[goods_name] = {"price": goods_price, "num": goods_num}
#                 print("商品添加成功")
#             else:
#                 print("商品已存在")
#         case "2":
#             goods_name = input("请输入修改商品名称")
#             if goods_name not in shopping_cart:
#                 print("商品不存在")
#             else:
#                 goods_price = float(input("请输入商品价格"))
#                 goods_num = int(input("请输入商品数量"))
#                 shopping_cart[goods_name] = {"price": goods_price, "num": goods_num}
#                 print("商品修改成功")
#         case "3":
#             goods_name = input("请输入删除商品名称")
#             if goods_name not in shopping_cart:
#                 print("商品不存在")
#             else:
#                 del shopping_cart[goods_name]
#                 print("商品删除成功")
#         case "4":
#             for goods_name in shopping_cart.keys():
#                 goods_info = shopping_cart[goods_name]
#                 print(f"商品名称:{goods_name} 商品价格:{goods_info["price"]} 商品数量:{goods_info["num"]}")
#         case "5":
#             print("程序退出")
#             break
#         case _:
#             print("非法操作")


# 教务管理系统
menu = """
##############菜单###############
          1.添加学生信息
          2.修改学生信息
          3.删除学生信息
          4.查询学生信息
          5.列出所有学生
          6.统计班级信息
          7.退出系统
################################
"""

print(menu)
student = {}
while True:
    code = input("请输入操作1-7")
    match code:
        case "1":
            student_name = input("请输入学生姓名")
            if student_name not in student.keys():
                student_chinese_score = int(input("请输入语文成绩"))
                student_math_score = int(input("请输入数学成绩"))
                student_english_score = int(input("请输入英语成绩"))
                student[student_name] = {"chinese" : student_chinese_score,
                                         "math" : student_math_score,
                                         "english" : student_english_score}
                print(f"添加{student_name}成功")
            else:
                print("该学生已存在")
        case "2":
            student_name = input("请输入需要修改的学生姓名")
            if student_name not in student.keys():
                print("该学生不存在")
            else:
                student_chinese_score = int(input("请输入修改后语文成绩"))
                student_math_score = int(input("请输入修改后数学成绩"))
                student_english_score = int(input("请输入修改后英语成绩"))
                student[student_name] = {"chinese": student_chinese_score,
                                         "math": student_math_score,
                                         "english": student_english_score}
                print(f"{student_name}的信息修改成功")
        case "3":
            student_name = input("请输入需要删除的学生姓名")
            if student_name not in student.keys():
                print("该学生不存在")
            else:
                del student[student_name]
        case "4":
            student_name = input("请输入查询的学生姓名")
            if student_name not in student.keys():
                print("该学生不存在")
            else:
                print(f"学生姓名:{student_name} "
                      f"语文成绩:{student[student_name]["chinese"]} "
                      f"数学成绩:{student[student_name]["math"]} "
                      f"英语成绩:{student[student_name]["english"]}")
        case "5":
            for student_name in student.keys():
                print(f"学生姓名:{student_name} "
                      f"语文成绩:{student[student_name]["chinese"]} "
                      f"数学成绩:{student[student_name]["math"]} "
                      f"英语成绩:{student[student_name]["english"]}")
        case "6":
            # student_score = []
            # for stu in student.items():
            #     student_score.append((stu[0],stu[1]["chinese"],stu[1]["math"],stu[1]["english"]))
            # chinese_score = [score[1] for score in student_score]
            # math_score = [score[2] for score in student_score]
            # english_score = [score[3] for score in student_score]
            # chinese_max = max(chinese_score)
            # math_max = max(math_score)
            # english_max = max(english_score)
            # chinese_min = min(chinese_score)
            # math_min = min(math_score)
            # english_min = min(english_score)
            # print(f"语文最高分:{chinese_max}分 最低分:{chinese_min}分 平均分:{sum(chinese_score) / len(chinese_score)}")
            # print("语文最高分学生:", end = "\t")
            # for score in student_score:
            #     if score[1] == chinese_max:
            #         print(score[0], end="\t")
            # print()
            # print("语文最低分学生:", end="\t")
            # for score in student_score:
            #     if score[1] == chinese_min:
            #         print(score[0], end="\t")
            # print()
            chinese_score = []
            math_score = []
            english_score = []
            for score in student.values():
                chinese_score.append(score["chinese"])
                math_score.append(score["math"])
                english_score.append(score["english"])
            chinese_score_max = max(chinese_score)
            math_score_max = max(math_score)
            english_score_max = max(english_score)
            chinese_score_min = min(chinese_score)
            math_score_min = min(math_score)
            english_score_min = min(english_score)
            chinese_score_avg = sum(chinese_score) / len(chinese_score)
            math_score_avg = sum(math_score) / len(math_score)
            english_score_avg = sum(english_score) / len(english_score)
            cmax_stu = [name for name, score in student.items() if score["chinese"] == chinese_score_max]
            cmin_stu = [name for name, score in student.items() if score["chinese"] == chinese_score_min]
            mmax_stu = [name for name, score in student.items() if score["math"] == math_score_max]
            mmin_stu = [name for name, score in student.items() if score["math"] == math_score_min]
            emax_stu = [name for name, score in student.items() if score["english"] == english_score_max]
            emin_stu = [name for name, score in student.items() if score["english"] == english_score_min]
            print("=========成绩统计==========")
            print(f"语文最高分:{chinese_score_max} 最低分{chinese_score_min} 平均分{chinese_score_avg}")
            print(f"语文最高分学生:{cmax_stu}")
            print(f"语文最低分学生:{cmin_stu}")
            print(f"数学最高分:{math_score_max} 最低分{math_score_min} 平均分{math_score_avg}")
            print(f"数学最高分学生:{mmax_stu}")
            print(f"数学最低分学生:{mmin_stu}")
            print(f"英语最高分:{english_score_max} 最低分{english_score_min} 平均分{english_score_avg}")
            print(f"英语最高分学生:{emax_stu}")
            print(f"英语最低分学生:{emin_stu}")
        case "7":
            break
        case _:
            print("输入有误")


