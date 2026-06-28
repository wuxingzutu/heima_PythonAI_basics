# 文件操作的路径写法
"""
路径写法1:
    相对路径: 从当前文件所在目录查找(推荐,可移植性更好)
        . : 当前目录 可以省略
        .. : 上一级目录
路径写法2:
    绝对路径: 磁盘中的路径 注意反斜杠'\'的转移
"""
with open("resources/望庐山瀑布.txt", "r", encoding="utf-8") as f:
    content = f.read()
    print(content)

with open("../第二章/file/寻隐者不遇.txt", "r", encoding="utf-8") as f:
    content = f.read()
    print(content)

# with open("D:\\Project01\\第二章\\file\\寻隐者不遇.txt", "r", encoding="utf-8") as f: # 两个反斜杠
# with open("D:/Project01/第二章/file/寻隐者不遇.txt", "r", encoding="utf-8") as f: # 一个正斜杠
with open(r"D:\Project01\第二章\file\寻隐者不遇.txt", "r", encoding="utf-8") as f: # r表示原始字符串
    content = f.read()
    print(content)

# 三种操作模式 r,w,a
# r: 从开头读
# w: 覆盖写, 如果本来有内容则删除, 如果文件不存在则创建
# a: 追加写, 如果文件不存在则创建
with open("resources/静夜思.txt", "a", encoding="utf-8") as f:
    f.write("追加内容\n")

with open("resources/静夜思.txt", "r", encoding="utf-8") as f:
    content = f.read()
    print(content)