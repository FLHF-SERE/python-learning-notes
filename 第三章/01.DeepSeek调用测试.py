import os
from openai import OpenAI

# 创建与AI大模型交互的客户端对象（DEEPSEEK_API_KEY是环境变量的名字，值就是你DeepSeek的API密钥）
client = OpenAI(api_key=os.environ.get('DEEPSEEK_API_KEY'),base_url="https://api.deepseek.com")

# 与AI大模型进行交互（参数：模型名称、消息列表、是否流式返回）
response = client.chat.completions.create(
    model="deepseek-chat",
    messages=[
        {"role": "system", "content": "你是一个非常聪明的AI助手，你的名字叫小聪！"},
        {"role": "user", "content": "你是谁，你能帮我干什么？"},
    ],
    stream=False,
)

# 打印AI大模型的回复
print(response.choices[0].message.content)