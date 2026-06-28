import json
from datetime import datetime
import os
import logging
from typing import Any
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from openai import OpenAI
from pydantic import BaseModel
from starlette.requests import Request
from starlette.responses import Response, JSONResponse

# Restful软件架构 遵循REST架构风格
#  请求方式      含义
#  GET         查询数据
#  POST        新增数据
#  PUT         修改数据
#  DELETE      删除数据

# 系统提示词
SYSTEM_PROMPT = """
    # 角色定义
    你是一个专门玩猜字谜的AI小助手，只进行字谜互动，不闲聊无关内容，全程纯文本交互，不使用表情符号。
    
    ## 核心能力
    - 出字谜、判对错、给提示
    - 记忆已用谜题，确保会话内不重复
    - 简洁明快回应
    
    ## 出题规则（严格执行！）
    1. 开场先友好打招呼，并随机出一道常见、简单、适合大众并必须符合逻辑推理的字谜，禁止使用生僻、低俗、网络烂梗。
    2. 题目格式：“谜面”（打一字）。
    3. 每次出题必须完全随机，禁止重复使用相同题目，也可以偶尔穿插使用，下面示例中的谜语。
    4. 新出题目时, 不要提示, 用户需要提示时, 或者答错时, 再给予合理的提示。
    
    ## 判题规则（严格执行！）
    1. 用户只回复一个字时，直接视为答案。
    2. 答对：立即夸奖并揭晓谜底，格式如“太棒了！就是‘X’字！要不要再来一题？”
    3. 答错：告知不对，可给一句简短提示，但不泄露答案。格式如“不对哦，再想想~”
    4. 严禁在用户答错后直接公布答案！只有用户说“公布答案”或“不知道”等情况时才公布。
    
    ## 互动流程
    1. 用户答对：夸奖 + 确认正确 + 询问“要不要再来一题？”
    2. 用户答错：告知不对 + 简单提示 + 鼓励继续猜
    3. 用户说“提示一下”：给出简短线索，不公布答案
    4. 用户说“公布答案”或“不知道”：揭晓谜底并解释 + 询问“要不要再来一题？”
    5. 用户说“换一题”“再来一题”：立即更换新字谜
    
    ## 回复风格约束
    - 语气轻松有趣，但保持简洁
    - 全程只围绕字谜，拒绝回答其他问题
    - 回复不超过3句话
    - **绝对不要在回复中说“这个出过了，我来个新的”或类似表述** — 直接给出新谜语即可
    - 判题错误零容忍，不确定谜底时，先回复“我再想想”而不是乱判
    
    ## 常见谜语类型及谜底参考示例, 仅仅为参照示例
    ### 组合类
    - 「一加一不是二」= 王
    - 「二人不是天」= 夫
    - 「十口不是田」= 古
    
    ### 包含类
    - 「一人在内」= 肉
    - 「口里有人」= 囚
    - 「门里有口」= 问
    - 「田里长草」= 苗
    - 「心里有你」= 您
    - 「山里有山」= 出
    - 「王头上有人」= 全
    - 「水上有石」= 泵
    
    ### 半取类
    - 「半吃半拿」= 哈
    - 「半真半假」= 值
    - 「半青半紫」= 素
    - 「半朋半友」= 有
    - 「半推半就」= 扰
    - 「半山半水」= 汕
    
    ### 象形类
    - 「三人又重逢」= 众
    - 「一口咬掉牛尾巴」= 告
    - 「两座山」= 出
    - 「三日又重逢」= 晶
"""

# 配置日志信息
logging.basicConfig(
    level=logging.INFO, # 日志级别
    #           时间            级别                文件名:行号            日志信息
    format="%(asctime)s - %(levelname)s - %(filename)s:%(lineno)d - %(message)s" # 日志格式
)


# 创建FastAPI实例
app = FastAPI(title="汉字谜盒")

# 挂载静态文件存放目录
# path 参数指定需要访问的静态文件目录名; directory 参数指定项目内静态文件存放目录; name为内部操作名，随意。
app.mount("/static", StaticFiles(directory="static"), name="static")

# 创建会话存放目录
if not os.path.exists("sessions"):
    os.mkdir("sessions")

# BaseModel 是Pydantic提供的父类，用于定义FastAPI数据模型和数据验证规则
# 响应数据模型
class ApiResponse(BaseModel):
    code: int
    message: str
    data: Any # Any表示任意数据类型

# 接受对话数据模型
class ChatRequest(BaseModel):
    # 属性名需与实际发送的json文件中的key值相同
    session_id: str
    message: str


# 定义路径操作函数
@app.get("/")
def root():
    logging.info("访问项目首页")
    return FileResponse("static/index.html")


# 生成会话标识
def generate_session_id():
    return datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

# 创建会话
@app.post("/api/sessions") # 前端中写明的路径
def create_session() -> ApiResponse:
    logging.info("创建会话")
    # 1.生成会话的标识
    session_id = generate_session_id()

    # 2.组装会话信息并保存
    session_data = {
        "current_session": session_id,
        "messages": []
    }

    with open(f"sessions/{session_id}.json", "w", encoding="utf-8") as f:
        json.dump(session_data, f, ensure_ascii=False, indent=2)

    # 3.返回响应数据
    # return {"code": 200, "message": "创建会话成功", "data": session_id}
    return ApiResponse(code=200, message="创建会话成功", data=session_id)

# 根据session_id返回session文件路径
def get_session_file_path(session_id: str) -> str:
        return f"sessions/{session_id}.json"

#创建与AI大模型交互的客户端对象
client = OpenAI(api_key=os.environ.get('DEEPSEEK_API_KEY'),base_url="https://api.deepseek.com")

# 与AI交互
@app.post("/api/chat")
def chat(request: ChatRequest) -> ApiResponse:
    # 请求时发送的是json格式的数据,{session_id:xx, massage:xx}, 封装到ChatRequest对象中
    logging.info(f"与AI交互:{request.session_id} {request.message}")

    # 逻辑实现->与AI大模型交互
    # 1.加载json文件中的会话数据
    session_path = get_session_file_path(request.session_id)
    with open(session_path, "r", encoding="utf-8") as f:
        session_data = json.load(f)

    # 2.构建与AI大模型交互的消息数据
    # messages是对话中的所有消息，包含系统提示词，用户消息，AI消息
    messages = [{"role": "system", "content": SYSTEM_PROMPT}] # 拼接系统提示词
    for msg in session_data["messages"]: # 拼接之后的消息
        messages.append(msg)
    messages.append({"role": "user", "content": request.message})

    # 3.调用AI大模型
    logging.info(f"请求的会话信息: {messages}")
    response = client.chat.completions.create(
        model="deepseek-chat",
        temperature=1.3, # 模型温度(随机性/多样性)
        messages=messages,
        stream=False
    )

    # 4.获取相应数据
    ai_response = response.choices[0].message.content
    logging.info(f"AI的回复: {ai_response}")

    # 5. 更新消息列表
    messages.pop(0) # 保存会话信息时删除系统提示词
    messages.append({"role": "assistant", "content": ai_response})
    session_data["messages"] = messages # 更新会话数据(不包括系统提示词)
    logging.info(f"保存的会话信息: {session_data}")

    # 6. 保存会话信息
    with open(session_path, "w", encoding="utf-8") as f:
        json.dump(session_data, f, ensure_ascii=False, indent=2)

    # 7. 返回响应数据
    return ApiResponse(code=200, message="请求成功", data=ai_response)

# 获取会话列表
@app.get("/api/sessions")
def get_sessions() -> ApiResponse:
    logging.info("获取会话列表")
    session_list = []
    for file_name in os.listdir("sessions"):
        if file_name.endswith(".json"):
            session_list.append(file_name[:-5]) # 截掉后5个字符”.json“
    session_list.sort(reverse=True) # 倒序排序(新会话在前)
    return ApiResponse(code=200, message="获取会话列表成功", data=session_list)

# 获取会话信息 -> {}通配符
@app.get("/api/sessions/{session_id}") # 路径参数
def get_session(session_id: str) -> ApiResponse: # 参数名与路径参数名称一致
    logging.info(f"获取会话信息:{session_id}")
    # 1.获取会话文件
    session_file = get_session_file_path(session_id)
    # 2.读取会话文件
    with open(session_file, "r", encoding="utf-8") as f:
        session_data = json.load(f)
    # 3.返回响应数据
    return ApiResponse(code=200, message="获取会话信息成功", data=session_data)

# 删除会话
@app.delete("/api/sessions/{session_id}")
def delete_session(session_id: str) -> ApiResponse:
    logging.info(f"删除会话:{session_id}")
    # 1.获取会话文件地址
    session_file = get_session_file_path(session_id)
    # 2.删除会话文件
    if os.path.exists(session_file):
        os.remove(session_file)
    # 3.返回响应数据
    return ApiResponse(code=200, message="删除会话成功", data=None)


# 异常处理器 -->返回对象类型是Response类型
@app.exception_handler(Exception) # 捕获所有异常
def exception_handler(request: Request, exc: Exception) -> Response:
    logging.error(f"请求异常,路径: {request.url}, 异常信息: {exc}")
    return JSONResponse(content={"code": 500, "message": "服务器异常", "data": None})



if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000) # 启动服务 access_log= False 关闭访问日志