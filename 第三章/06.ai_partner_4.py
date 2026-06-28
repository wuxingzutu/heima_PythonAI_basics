import json
import streamlit as st
import os
from datetime import datetime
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

# 保存会话信息函数
def save_session():
    if st.session_state.current_session:
        # 构建新的会话对象
        session_data = {
            "nickname": st.session_state.nickname,
            "character": st.session_state.character,
            "current_session": st.session_state.current_session,
            "messages": st.session_state.messages
        }
        # 创建一个sessions文件夹用来存储会话信息
        if not os.path.exists("sessions"):
            os.mkdir("sessions")
        with open(f"sessions/{st.session_state.current_session}.json", "w", encoding="utf-8") as f:
            json.dump(session_data, f, ensure_ascii=False, indent=4)

# 加载所有的会话列表信息
def load_sessions():
    session_list = []
    # 加载sessions目录下的所有json文件
    if os.path.exists("sessions"):
        file_list = os.listdir("sessions") # 将所有文件名存入列表中
        for filename in file_list:
            if filename.endswith(".json"):
                session_list.append(filename[:-5]) # 字符串切片，只存文件名
    session_list.sort(reverse=True) # 排序，降序排列
    return session_list

# 加载指定会话信息
def load_session(session_name):
    if os.path.exists(f"sessions/{session_name}.json"):
        # 读取会话数据
        try:
            with open(f"sessions/{session_name}.json", "r", encoding="utf-8") as f:
                session_data = json.load(f)
                st.session_state.messages = session_data["messages"]
                st.session_state.nickname = session_data["nickname"]
                st.session_state.character = session_data["character"]
                st.session_state.current_session = session_name
        except Exception as e:
            st.error(f"加载会话数据失败")

def delete_session(session_name):
    try:
        if os.path.exists(f"sessions/{session_name}.json"):
            os.remove(f"sessions/{session_name}.json") # 删除文件
    except Exception as e:
        st.error(f"删除会话数据失败")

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
# 初始化伴侣昵称
if "nickname" not in st.session_state:
    st.session_state.nickname = "小甜甜"
# 初始化伴侣性格
if "character" not in st.session_state:
    st.session_state.character = "开朗活泼"
# 会话标识
if "current_session" not in st.session_state:
    st.session_state.current_session = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    print(st.session_state.current_session)

# 展示当前对话名
st.text(f"当前对话{st.session_state.current_session}")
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
    # 会话信息
    subheader("AI控制面板")
    if st.button("新建会话", icon="✏️", width="stretch"):
        # 1.保存当前会话信息
        save_session()

        # 2.创建新的会话
        if st.session_state.messages: # 如果聊天消息非空，新建会话
            st.session_state.messages = []
            st.session_state.current_session = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            save_session()
            st.rerun() # 重新运行当前页面

    # 会话历史
    st.text("会话历史")
    session_list = load_sessions()
    for session in session_list:
        # st.button(session, icon="🗒️")
        # st.button("", icon="❌️")
        col1,col2 = st.columns([4,1]) # 分列
        with col1:
            # 三元运算符: 如果条件为真则返回表达式1的值，否则返回表达式2的值 -> 语法: 表达式1 if 条件 else 表达式2
            # 当type为"primary"时，按钮颜色为红色，为"secondary"时，按钮颜色透明
            if st.button(session, width= "stretch", icon="🗒️", key = f"load_{session}", type= "primary" if session == st.session_state.current_session  else "secondary"):
                # 加载会话信息
                load_session(session)
                st.rerun()
        with col2:
            if st.button("", width= "stretch", icon="❌️", key = f"delete_{session}"):
                # 删除会话
                delete_session(session)
                if session == st.session_state.current_session: # 如果当前会话被删除
                    st.session_state.clear() # 清空会话信息
                st.rerun()

    st.divider() # 分隔线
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
    # 每响应一句就往文件里存一次
    save_session()
