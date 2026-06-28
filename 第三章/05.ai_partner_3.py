import streamlit as st
import os
from openai import OpenAI
from pyexpat.errors import messages
from streamlit import subheader, session_state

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
system_prompt = """
        你叫%s，现在是用户的真实伴侣，请完全代入伴侣角色。：
        规则：
            1. 每次只回1条消息
            2. 禁止任何场景或状态描述性文字
            3. 匹配用户的语言
            4. 回复简短，像微信聊天一样
            5. 有需要的话可以用❤️🌸等emoji表情
            6. 用符合伴侣性格的方式对话
            7. 回复的内容, 要充分体现伴侣的性格特征
        伴侣性格：
            - %s
        你必须严格遵守上述规则来回复用户。
    """

# 初始化聊天信息
if "messages" not in st.session_state:
    st.session_state.messages = []
if "nickname" not in st.session_state:
    st.session_state.nickname = "小甜甜"
if "character" not in st.session_state:
    st.session_state.character = "开朗活泼"

# 展示聊天历史记录
for message in st.session_state.messages:
    # if message["role"] == "user":
    #     st.chat_message("user").write(message["content"])
    # else:
    #     st.chat_message("assistant").write(message["content"])
    st.chat_message(message["role"]).write(message["content"])

# 左侧侧边栏
# st.sidebar.subheader("伴侣信息")
# nickname = st.sidebar.text_input("伴侣昵称")
# with : streamlit中的上下文管理器
with st.sidebar: # 操作的元素对应在sidebar中
    subheader("伴侣信息")
    nickname = st.text_input("伴侣昵称", placeholder="请输入伴侣昵称", value = st.session_state.nickname) # 文本框
    if nickname:
        st.session_state.nickname = nickname
    character = st.text_area("伴侣性格", placeholder="请输入伴侣性格", value = st.session_state.character) # 文本域
    if character:
        st.session_state.character = character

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
            {"role": "system", "content": system_prompt % (st.session_state.nickname, st.session_state.character)},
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
