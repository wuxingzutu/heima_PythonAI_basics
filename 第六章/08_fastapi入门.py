# FastAPI 是一个Python Web框架,用来构建API接口服务
from fastapi import FastAPI

# 创建一个FastAPI实例
app = FastAPI()

# 创建一个路由(API接口) --> 该函数的返回值表示API接口返回的数据
@app.get("/") # 路由路径为'/', 请求方式为GET
def root():
    return {"message": "Hello World"}

@app.get("/users")
def get_users():
    return [
        {"id": 1,"name": "张三"},
        {"id": 2,"name": "李四"},
        {"id": 3,"name": "王五"}
    ]

# 运行FastAPI应用

# 1\ 命令行
# ① uvicorn 08_fastapi入门:app --reload
# ② fastapi dev .\08_fastapi入门.py

# 2\ uvicorn(轻量级Web服务器)
if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000) # host指定能访问的主机IP