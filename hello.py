print("Hello, AI编程世界！")

name = input("请输入你的名字：")
mood = input("今天心情怎么样？").strip()

print(f"你好，{name}，欢迎开始AI辅助编程学习")

if any(word in mood for word in ("开心", "高兴", "快乐", "愉快", "好")):
    print(f"太好了，{name}！保持这份好心情，今天一定能学得很顺利。")
elif any(word in mood for word in ("难过", "伤心", "不好", "低落", "郁闷")):
    print(f"没关系，{name}。编程学习可以慢慢来，先写一行代码，就是很好的开始。")
elif any(word in mood for word in ("累", "疲惫", "困", "忙")):
    print(f"辛苦了，{name}。今天可以先学一点轻松的内容，不必给自己太大压力。")
elif any(word in mood for word in ("一般", "还行", "普通", "平常")):
    print(f"平稳的一天也不错，{name}。我们一起把今天的学习安排得刚刚好。")
else:
    print(f"收到，{name}。无论今天是什么状态，开始动手写代码就已经很棒了。")
