# 请在这里完成你的终端智能对话程序。
# 你需要：
# 1. 读取环境变量中的 DEEPSEEK_API_KEY
# 2. 调用 DeepSeek API
# 3. 实现终端输入
# 4. 实现流式输出
# 5. 支持 exit / quit / q 退出
#!/usr/bin/env python3
"""
DeepSeek 终端智能对话程序
支持流式输出和多轮对话
"""

import os
import sys
from openai import OpenAI
from dotenv import load_dotenv

# 加载环境变量（自动读取 .env 文件）
load_dotenv()

def get_api_key():
    """从环境变量获取 API Key"""
    api_key = os.environ.get("DEEPSEEK_API_KEY")
    if not api_key:
        print("=" * 50)
        print("错误: 未找到 DEEPSEEK_API_KEY 环境变量")
        print("=" * 50)
        print("\n请通过以下方式之一配置 API Key：\n")
        print("方式1 - 创建 .env 文件：")
        print("  在当前目录创建 .env 文件，内容为：")
        print("  DEEPSEEK_API_KEY=你的API密钥\n")
        print("方式2 - 设置环境变量：")
        print("  PowerShell: $env:DEEPSEEK_API_KEY='你的API密钥'")
        print("  CMD: set DEEPSEEK_API_KEY=你的API密钥")
        print("\n获取 API Key: https://platform.deepseek.com/")
        print("=" * 50)
        sys.exit(1)
    return api_key

def chat_with_deepseek():
    """主对话函数"""
    api_key = get_api_key()
    
    try:
        client = OpenAI(
            api_key=api_key,
            base_url="https://api.deepseek.com",
            timeout=30.0  # 设置超时时间
        )
    except Exception as e:
        print(f"初始化客户端失败: {e}")
        sys.exit(1)
    
    messages = []
    
    # 显示欢迎信息
    print("\n" + "=" * 60)
    print("🤖 DeepSeek 智能对话助手".center(58))
    print("=" * 60)
    print("📝 命令:")
    print("   • exit, quit, q  - 退出程序")
    print("   • clear, cls     - 清空对话历史")
    print("   • history        - 查看对话历史")
    print("-" * 60)
    
    while True:
        try:
            # 获取用户输入
            user_input = input("\n👤 你: ").strip()
            
            # 检查退出命令
            if user_input.lower() in ['exit', 'quit', 'q']:
                print("\n👋 再见！感谢使用 DeepSeek 对话助手\n")
                break
            
            # 清空历史命令
            if user_input.lower() in ['clear', 'cls']:
                messages = []
                print("✅ 对话历史已清空")
                continue
            
            # 查看历史命令
            if user_input.lower() == 'history':
                if not messages:
                    print("📭 暂无对话历史")
                else:
                    print("\n" + "=" * 50)
                    print("对话历史记录")
                    print("=" * 50)
                    for i, msg in enumerate(messages, 1):
                        role = "👤 用户" if msg["role"] == "user" else "🤖 DeepSeek"
                        print(f"\n{i}. {role}:")
                        # 限制显示长度
                        content = msg["content"]
                        if len(content) > 100:
                            content = content[:100] + "..."
                        print(f"   {content}")
                    print("=" * 50)
                continue
            
            # 跳过空输入
            if not user_input:
                continue
            
            # 添加用户消息到历史
            messages.append({"role": "user", "content": user_input})
            
            # 显示助手提示
            print("\n🤖 DeepSeek: ", end="", flush=True)
            
            full_response = ""
            
            try:
                # 调用 API 并流式输出
                response = client.chat.completions.create(
                    model="deepseek-chat",
                    messages=messages,
                    stream=True,
                    temperature=0.7,
                    max_tokens=2000  # 限制最大输出长度
                )
                
                # 逐字输出
                for chunk in response:
                    if chunk.choices[0].delta.content:
                        content = chunk.choices[0].delta.content
                        print(content, end="", flush=True)
                        full_response += content
                
                print()  # 换行
                
                # 添加助手回复到历史
                if full_response:
                    messages.append({"role": "assistant", "content": full_response})
                else:
                    print("⚠️  未收到有效回复，请重试")
                    messages.pop()  # 移除失败的用户消息
                    
            except Exception as e:
                print(f"\n❌ API 调用失败: {str(e)}")
                # 移除刚才添加的用户消息，避免历史错误
                messages.pop()
                
                # 提供具体错误建议
                error_msg = str(e).lower()
                if "api key" in error_msg or "authentication" in error_msg:
                    print("💡 提示: API Key 无效，请检查配置")
                elif "timeout" in error_msg:
                    print("💡 提示: 请求超时，请检查网络连接")
                elif "rate" in error_msg:
                    print("💡 提示: 请求频率过高，请稍后再试")
                
        except KeyboardInterrupt:
            print("\n\n👋 再见！感谢使用 DeepSeek 对话助手\n")
            break
            
        except EOFError:
            print("\n\n👋 再见！感谢使用 DeepSeek 对话助手\n")
            break

def main():
    """主函数"""
    # 检查 Python 版本
    if sys.version_info < (3, 7):
        print("❌ 错误: 需要 Python 3.7 或更高版本")
        print(f"当前版本: Python {sys.version}")
        sys.exit(1)
    
    # 启动对话
    chat_with_deepseek()

if __name__ == "__main__":
    main()