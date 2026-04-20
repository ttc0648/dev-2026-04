# DeepSeek 终端智能对话程序

## 项目简介

这是一个使用 Python 调用 DeepSeek API 实现的命令行对话程序，支持流式输出和多轮对话。

## 完成内容

- ✅ 使用 venv 创建虚拟环境
- ✅ 安装依赖包（openai、python-dotenv）
- ✅ 通过环境变量或 .env 文件读取 API Key
- ✅ 调用 DeepSeek API 实现对话
- ✅ 终端交互式输入输出
- ✅ 流式输出（边收边打印）
- ✅ 支持 exit/quit/q 退出命令
- ✅ 支持 clear/cls 清空历史、history 查看历史

## 运行方式

### 1. 创建并激活虚拟环境

```bash
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# 或 .venv\Scripts\Activate.ps1  # Windows
2. 安装依赖
bash
pip install -r requirements.txt
3. 配置 API Key
方式一：创建 .env 文件

bash
# 复制示例文件
cp .env.example .env
# 编辑 .env，填入真实 API Key
DEEPSEEK_API_KEY=sk-你的密钥
方式二：设置环境变量

bash
# PowerShell
$env:DEEPSEEK_API_KEY="sk-你的密钥"
4. 运行程序
bash
python main.py
实现思路
使用 load_dotenv() 加载 .env 文件中的环境变量

通过 os.environ.get() 获取 API Key

初始化 OpenAI 客户端，指向 DeepSeek API 地址

维护 messages 列表保存对话历史

调用 API 时开启 stream=True 实现流式输出

逐块接收并打印回复内容，同时保存完整回复

项目结构
text
.
├── main.py              # 主程序
├── requirements.txt     # 依赖列表
├── .env.example        # 环境变量示例
└── README.md           # 项目说明