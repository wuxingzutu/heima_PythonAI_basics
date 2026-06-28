import json

# 写入json数据文件 dump()序列化
user = {
    "name": "张三",
    "age": 18,
    "gender": "男",
    "hobby": ["reading", "swimming"]
}

with open("resources/user.json", "w", encoding="utf-8") as f:
    # ensure_ascii: 默认为True，将非ASCII码字符进行转义。设为False时不会转义，能够保存中文
    # indent=2: 添加缩进(格式化)
    json.dump(user, f, ensure_ascii=False, indent=2)

# 读取json数据文件 load()反序列化
with open("resources/user.json", "r", encoding="utf-8") as f:
    user = json.load(f)
    print(user)