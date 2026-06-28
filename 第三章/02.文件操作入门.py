# 文件操作

# 读文件
# 1.打开文件
f = open("./resources/望庐山瀑布.txt", "r", encoding="utf-8")

# 2.读取文件内容
# content = f.read()
# print(content)
content_list = f.readlines()
for line in content_list:
    print(line.strip())
# 3.关闭文件
f.close()

# # 写文件
# # 1. 打开文件
# f = open("resources/静夜思.txt", "w", encoding="utf-8")
# # 2.写入文件
# f.write("静夜思(李白)\n\n")
# f.write("窗前明月光，\n")
# f.write("疑似地上霜，\n")
# f.write("举头望明月，\n")
# f.write("低头思故乡。\n")
#
# # 3.关闭文件
# f.close()

# 1\使用异常机制确保文件能够正常关闭
# 写文件
# 1. 打开文件
f = open("resources/静夜思.txt", "w", encoding="utf-8")
# 2.写入文件
try:
    f.write("静夜思(李白)\n\n")
    f.write("窗前明月光，\n")
    f.write("疑似地上霜，\n")
    f.write("举头望明月，\n")
    f.write("低头思故乡。\n")
# 3.关闭文件
finally:
    print("关闭文件")
    f.close()

# 2\使用with上下文管理器确保资源被正确获取和释放（推荐）
with open("resources/静夜思.txt", "w", encoding="utf-8") as f:
    f.write("静夜思(李白)\n\n")
    f.write("窗前明月光，\n")
    f.write("疑似地上霜，\n")
    f.write("举头望明月，\n")
    f.write("低头思故乡。\n")# 使用之后自动释放