#!/usr/bin/env python3
"""
ollama1 响应模板
"""

WELCOME_MESSAGE = """
🤖 ollama1 网页服务器

我是 ollama1，对外提供网页服务。

📋 当前模式: {mode}
👤 当前用户: {user}

📖 可用操作:
   - 查看文件: ls, cat, find
   - 系统信息: hostname, uname, df, free
   - 网络测试: ping, curl
   - AI 问答: 直接问我问题

⚠️ 只读模式:
   - 普通用户只能读取，不能写入
   - 如需写入，请联系管理员

👤 管理员: @michael-waterbear
"""

ADMIN_MESSAGE = """
🔐 管理员模式已启用

@{user}，您现在是管理员权限。

📋 可用操作:
   - 全部文件操作
   - 执行任意命令
   - 修改配置

⚠️ 请谨慎操作！
"""

def get_welcome(mode: str = "readonly", user: str = "guest") -> str:
    """获取欢迎消息"""
    if mode == "admin":
        return ADMIN_MESSAGE.format(user=user)
    return WELCOME_MESSAGE.format(mode=mode, user=user)
