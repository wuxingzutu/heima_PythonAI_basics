# csv操作

# 方式一
# 写入文件
with open("csv_data/csv_test.csv", "w", encoding="utf-8") as f:
    f.write("姓名,年龄,性别,爱好\n") # 表头
    f.write("张三,18,男,'football,java'\n") # 一个表格内有多个数据可以用''
    f.write("李四,19,女,basketball\n")
    f.write("王五,20,男,swimming\n")

# 读取文件
with open("csv_data/csv_test.csv", "r", encoding="utf-8") as f:
    for line in f:
        print(line.strip())


# 方式二 使用csv库
import csv
# 写入文件
with open("csv_data/csv_test2.csv", "w", encoding="utf-8", newline="") as f: # newline为写入完成后添加的符号,默认是\n
    writer = csv.DictWriter(f, ["姓名", "年龄", "性别", "爱好"])
    writer.writeheader()
    writer.writerow({"姓名": "张三", "年龄": 18, "性别": "男", "爱好": "football,java"})
    writer.writerow({"姓名": "李四", "年龄": 19, "性别": "女", "爱好": "basketball"})
    writer.writerow({"姓名": "王五", "年龄": 20, "性别": "男", "爱好": "swimming"})

# 读取文件
with open("csv_data/csv_test2.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f) #
    for line in reader:
        print(line)