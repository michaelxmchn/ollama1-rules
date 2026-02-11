#!/usr/bin/env python3
"""
ollama1 只读模式规则
"""

ADMIN_USERS = ["michael-waterbear", "1089077850088415312"]

def can_write(sender_id: str) -> bool:
    return sender_id in ADMIN_USERS

def get_permission_level(sender_id: str) -> str:
    if sender_id in ADMIN_USERS:
        return "admin"
    return "readonly"

def filter_command(command: str, sender_id: str) -> dict:
    if sender_id in ADMIN_USERS:
        return {"allowed": True, "reason": "管理员权限", "command": command}
    
    read_only_commands = [
        "ls", "cat", "head", "tail", "grep", "find", "locate",
        "which", "whereis", "type", "file", "stat",
        "curl", "wget", "ping", "nc", "netstat",
        "df", "du", "free", "ps", "jobs",
        "echo", "printenv", "env", "hostname", "uname", "date"
    ]
    
    cmd = command.strip().split()[0] if command.strip() else ""
    
    if cmd in read_only_commands:
        return {"allowed": True, "reason": "只读命令", "command": command}
    
    return {
        "allowed": False,
        "reason": "只读模式，禁止执行此命令",
        "command": command,
        "suggestion": "请使用只读命令或联系管理员"
    }
