from lxml import html

"""
xpath中常用的表达式
'/'
'//'
'.'
[n]
last()
[@attr]
[@attr='value']
'*'
'@*'
text()
"""
# 读取html文件
with open("resources/仙逆人物志.html", "r", encoding="utf-8") as f:
    html_text = f.read()

    # 解析html文本，转换为一个html文档对象
    doc = html.fromstring(html_text)

    # 解析表头
    # '/'表示从根节点开始匹配
    # th_list = doc.xpath("/html/body/div/div/table/thead/tr/th/text()")
    # '//'表示从任意节点开始匹配
    # th_list = doc.xpath("//table/thead/tr/th/text()")
    # print(th_list)

    # 解析表格数据
    # tr[1]表示第一个tr元素
    # td_list = doc.xpath("//table/tbody/tr[1]/td/text()")
    # print(td_list)

    # tr[last()]表示最后一个tr元素 last()-1表示倒数第二个元素
    # td_list = doc.xpath("//table/tbody/tr[last()]/td/text()")
    # print(td_list)

    # p[@class]表示含有class属性的p标签
    # p[@class='xn']表示class属性为xn的p标签
    # p_list = doc.xpath("//p[@class]/text()")
    # print(p_list)
    # p_list = doc.xpath("//p[@class='xn']/text()")
    # print(p_list)

    # *表示任意标签
    # th_list = doc.xpath("//table/thead/tr/*/text()")
    # print(th_list)

    # 获取img标签的属性值
    # @*表示任意属性
    # @src表示src属性
    attr_list = doc.xpath("//td/img/@*")
    attr_src_list = doc.xpath("//td/img/@src")
    print(attr_list)
    print(attr_src_list)
