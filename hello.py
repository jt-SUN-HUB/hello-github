# 我的第一个 GitHub 小代码：给朋友打招呼
def greet(name, times=1):
    """向 name 打 times 次招呼"""
    messages = []
    for i in range(1, times + 1):
        messages.append(f"你好，{name}！这是第 {i} 次问候～")
    return "\n".join(messages)

if __name__ == "__main__":
    print(greet("哒哒哒", 2))
    print("-" * 30)
    print(greet("AI 助手"))
