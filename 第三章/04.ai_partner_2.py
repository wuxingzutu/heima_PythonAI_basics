import streamlit as st
import os
from openai import OpenAI
from pyexpat.errors import messages

# 设置页面配置项

st.set_page_config(
    page_title="AI智能伴侣",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={}
)

# 大标题
st.title("AI智能伴侣")

# Logo
st.logo("resources/logo.png")

#创建与AI大模型交互的客户端对象
client = OpenAI(api_key=os.environ.get('DEEPSEEK_API_KEY'),base_url="https://api.deepseek.com")

# 系统提示词
system_prompt = "你的名字叫小甜甜，是一个温柔的助理"

# 初始化聊天信息
if "messages" not in st.session_state:
    st.session_state.messages = []

# 展示聊天历史记录
for message in st.session_state.messages:
    # if message["role"] == "user":
    #     st.chat_message("user").write(message["content"])
    # else:
    #     st.chat_message("assistant").write(message["content"])
    st.chat_message(message["role"]).write(message["content"])

# 输入框
prompt = st.chat_input("请输入您的问题")
if prompt: # 字符串自动转化为布尔值
    st.chat_message("user").write(prompt)
    print(">>>调用AI大模型,提示词: ", prompt)
    # 保存用户输入的提示词
    st.session_state.messages.append({"role": "user", "content": prompt})

    # 调用AI大模型
    print(
        "历史记录解包",
        *st.session_state.messages, # 解包列表
    )
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": system_prompt},
            *st.session_state.messages, # 解包列表
            {"role": "user", "content": prompt},

        ],
        stream=True
    )
    # # 输出大模型返回的结果 非流式输出
    # print(">>>大模型返回结果:", response.choices[0].message.content)
    # st.chat_message("assistant").write(response.choices[0].message.content)

    # 输出大模型返回的结果 流式输出
    response_message = st.empty() # 创建一个空的消息框

    full_response = ""
    for chunk in response:
       if chunk.choices[0].delta.content is not None:
            content = chunk.choices[0].delta.content
            full_response += content
            # st.chat_message("assistant").write(full_response) # 会生成多个消息框 不符合要求
            response_message.chat_message("assistant").write(full_response)
    # 保存大模型返回的数据
    st.session_state.messages.append({"role": "assistant", "content": full_response})
