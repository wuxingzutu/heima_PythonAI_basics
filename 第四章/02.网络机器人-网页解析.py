from lxml import html

# 读取html文件
with open("resources/仙逆人物志.html", "r", encoding="utf-8") as f:
    html_text = f.read()

    # 将解析html的文本转换为一个文档对象
    doc = html.fromstring(html_text)

    # 解析表头 - xpath语法
    th_list = doc.xpath("//table/thead/tr/th/text()")
    print(th_list)

    # 解析表格中的数据 - xpath语法
    # 第一行的数据
    td_list1 = doc.xpath("//table/tbody/tr[1]/td/text()")
    print(td_list1)

    # 所有行的数据
    tr_list = doc.xpath("//table/tbody/tr")
    for tr in tr_list:
        td_list = tr.xpath("./td/text()")
        print(td_list)

