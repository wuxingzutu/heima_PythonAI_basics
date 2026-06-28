import streamlit as st

# 设置页面配置项

st.set_page_config(
    page_title="Streamlit",
    page_icon="🧊",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': "https://docs.streamlit.io/develop/api-reference/configuration/st.set_page_config",
        'Report a bug': "https://www.baidu.com",
        'About': "# 这是一个Streamlit入门程序"
    }
)

# 标题
st.title("Streamlit入门演示")
st.header("Streamlit一级标题")
st.subheader("Streamlit二级标题")

# 段落文字
st.write("布偶猫是一种非常受欢迎的猫咪品种，以温柔的性格和出众的外表著称。它们就像是猫中的'小狗狗'，非常亲人，喜欢陪伴在主人身边。")

# 图片
# st.image("./resources/cat.jpg", width=300)
st.image("resources/cat.jpg", width=300) # 当前文件夹可以省略 ‘./’

# 音频
st.audio("resources/news.mp3")

# 视频
st.video("resources/news.mp4")

# Logo
st.logo("resources/logo.png")

# 表格
Student_data = { # 学生数据字典
    "姓名" : ["王林", "李沐婉", "贝罗", "石肖"],
    "学号" : ["1", "2", "3", "4"],
    "语文" : ["99", "88", "77", "66"],
    "数学" : ["99", "88", "77", "66"],
    "英语" : ["99", "88", "77", "66"]
}
st.table(Student_data)

# 输入值
name = st.text_input("请输入姓名")
password = st.text_input("请输入密码", type="password")
st.write("你好,", name)

# 单选按钮
gender= st.radio("请输入您的性别",["男", "女"], index=1)
st.write(f"您的性别为{gender}")