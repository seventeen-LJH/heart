import tkinter as tk
import random
import threading
import time

def show_warn_tip():
    # 创建窗口
    window = tk.Tk()
    
    # 获取屏幕宽高
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    
    # 窗口尺寸扩大1.5倍
    window_width = 270  # 180 * 1.5 = 270
    window_height = 75  # 50 * 1.5 = 75
    x = random.randrange(0, screen_width - window_width)
    y = random.randrange(0, screen_height - window_height)
    
    # 设置窗口标题和位置
    window.title('111')
    window.geometry(f"{window_width}x{window_height}+{x}+{y}")
    
    # 关心生活健康的话语（30条）
    tips = [
        '好好吃饭', '好好休息', '一直喜欢你', '天天开心',
        '多喝水哦', '永远爱你', '少熬夜哦', '你最漂亮',
        '我爱你', '宝宝乖乖', '你最好看', '***最美',
        '小心生病', '别太劳累', '没烦恼', '多吃水果',
        '我一直在', '好好爱自己', '期待下一次见面', '每天都很想你',
        '霉运全走开', '迟早暴富', '永远漂亮', '我喜欢你',
        '身体健康', '坏心情全走开', '我很想你', '一切如愿',
        '****', '一直在♥'
    ]
    
    tip = random.choice(tips)
    
    # 更多背景颜色选择
    bg_colors = [
        'lightpink', 'skyblue', 'lightgreen', 'lavender', 'lightyellow',
        'plum', 'coral', 'bisque', 'aquamarine', 'mistyrose', 'honeydew',
        'peachpuff', 'paleturquoise', 'lavenderblush', 'oldlace', 'lemonchiffon',
        'lightcyan', 'lightgray', 'lightpink', 'lightsalmon', 'lightseagreen',
        'lightskyblue', 'lightslategray', 'lightsteelblue', 'lightyellow'
    ]
    bg = random.choice(bg_colors)
    
    # 先创建并显示Label，再设置窗口属性
    label = tk.Label(
        window, 
        text=tip, 
        bg=bg, 
        font=('仿宋', 18),
        width=15,
        height=2
    )
    label.pack()
    
    # 立即更新窗口显示
    window.update()
    
    # 窗口置顶
    window.attributes('-topmost', True)
    
    # 3秒自动关闭（加快关闭速度，避免长期占用资源）
    window.after(10000, window.destroy)
    
    window.mainloop()

if __name__ == "__main__":
    # 根据屏幕大小计算所需窗口数量（确保铺满）
    window_count = 300  # 减少窗口数量，避免过于密集
    
    # 快速创建窗口（缩短间隔）
    for i in range(window_count):
        t = threading.Thread(target=show_warn_tip)
        t.daemon = True  # 守护线程，主程序退出时自动结束
        t.start()
        time.sleep(0.01)  # 极短间隔，快速创建

    # 保持主程序运行
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        # 按Ctrl+C退出
        pass