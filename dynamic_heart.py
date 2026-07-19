import turtle
import math
import time

def draw_heart(t, size=1):
    """
    使用turtle库绘制动态爱心
    参数方程: (16*sin^3(t), 13*cos(t) - 5*cos(2t) - 2*cos(3t) - cos(4t))
    """
    points = []
    
    # 生成爱心的点坐标
    for i in range(0, 360, 2):
        angle = math.radians(i)
        x = 16 * math.sin(angle) ** 3
        y = 13 * math.cos(angle) - 5 * math.cos(2 * angle) - 2 * math.cos(3 * angle) - math.cos(4 * angle)
        points.append((x * size, y * size))
    
    return points

def animate_heart():
    """
    动态爱心动画效果（抖音风格）
    """
    screen = turtle.Screen()
    screen.setup(width=800, height=800)
    screen.bgcolor("black")
    screen.title("💖 动态爱心 💖")
    
    pen = turtle.Turtle()
    pen.speed(0)
    pen.hideturtle()
    
    # 颜色渐变列表
    colors = ["#FF1493", "#FF69B4", "#FFB6C1", "#FFC0CB", "#FF0000", "#FF4500", "#FF6347"]
    
    # 绘制多层爱心产生3D效果
    for frame in range(20):
        screen.clear()
        screen.bgcolor("black")
        
        # 缩放效果
        scale = 0.8 + 0.2 * math.sin(frame * 0.3)
        
        # 绘制多个爱心层
        for layer in range(3):
            points = draw_heart(None, size=10 + layer * 3)
            color = colors[(frame + layer) % len(colors)]
            
            pen.penup()
            pen.goto(points[0])
            pen.pendown()
            pen.pencolor(color)
            pen.pensize(2 - layer * 0.5)
            
            for point in points[1:]:
                pen.goto(point[0] * scale, point[1] * scale)
        
        # 添加文字效果
        pen.penup()
        pen.goto(0, -150)
        pen.pencolor("white")
        pen.write("💖 I LOVE YOU 💖", align="center", font=("Arial", 20, "bold"))
        
        screen.update()
        time.sleep(0.1)
    
    turtle.done()

def particle_heart():
    """
    粒子爱心效果（更抖音范儿）
    """
    import random
    
    screen = turtle.Screen()
    screen.setup(width=1000, height=1000)
    screen.bgcolor("black")
    screen.title("✨ 粒子爱心 ✨")
    screen.tracer(0)
    
    particles = []
    
    # 生成爱心轮廓点
    heart_points = draw_heart(None, size=20)
    
    # 在爱心轮廓上生成粒子
    for point in heart_points:
        for _ in range(3):  # 每个点生成多个粒子
            x = point[0] + random.uniform(-5, 5)
            y = point[1] + random.uniform(-5, 5)
            vx = random.uniform(-2, 2)
            vy = random.uniform(-2, 2)
            color = random.choice(["#FF1493", "#FF69B4", "#FF0000", "#FFB6C1"])
            particles.append({
                'x': x, 'y': y,
                'vx': vx, 'vy': vy,
                'color': color,
                'life': 100
            })
    
    pen = turtle.Turtle()
    pen.hideturtle()
    pen.speed(0)
    
    # 动画循环
    for frame in range(300):
        screen.clear()
        screen.bgcolor("black")
        
        # 更新粒子
        for particle in particles:
            # 更新位置
            particle['x'] += particle['vx']
            particle['y'] += particle['vy']
            
            # 重力效果
            particle['vy'] -= 0.1
            
            # 绘制粒子
            pen.penup()
            pen.goto(particle['x'], particle['y'])
            pen.pencolor(particle['color'])
            pen.pensize(3)
            pen.dot()
            
            # 生命值减少
            particle['life'] -= 1
        
        # 移除已死亡的粒子，添加新粒子
        particles = [p for p in particles if p['life'] > 0]
        
        # 定期添加新粒子
        if frame % 3 == 0:
            idx = random.randint(0, len(heart_points) - 1)
            point = heart_points[idx]
            particles.append({
                'x': point[0] + random.uniform(-5, 5),
                'y': point[1] + random.uniform(-5, 5),
                'vx': random.uniform(-1, 1),
                'vy': random.uniform(-1, 1),
                'color': random.choice(["#FF1493", "#FF69B4", "#FF0000", "#FFB6C1", "#FFD700"]),
                'life': 100
            })
        
        # 添加文字
        pen.penup()
        pen.goto(0, -250)
        pen.pencolor("white")
        pen.write("✨ Forever Love ✨", align="center", font=("Arial", 24, "bold"))
        
        screen.update()
        time.sleep(0.05)
    
    turtle.done()

def beat_heart():
    """
    跳动的爱心（心跳效果）
    """
    screen = turtle.Screen()
    screen.setup(width=800, height=800)
    screen.bgcolor("#1a1a2e")
    screen.title("💗 心跳爱心 💗")
    screen.tracer(0)
    
    pen = turtle.Turtle()
    pen.hideturtle()
    pen.speed(0)
    
    # 心跳动画
    for frame in range(80):
        screen.clear()
        screen.bgcolor("#1a1a2e")
        
        # 模拟心跳节奏
        beat = math.sin(frame * 0.1) ** 2
        scale = 10 + beat * 3
        
        points = draw_heart(None, size=scale)
        
        # 绘制爱心
        pen.penup()
        pen.goto(points[0])
        pen.pendown()
        
        # 颜色随时间变化
        color_intensity = 150 + int(100 * beat)
        color_hex = f"#{hex(255)[2:].zfill(2)}{hex(color_intensity)[2:].zfill(2)}{hex(color_intensity)[2:].zfill(2)}"
        
        pen.pencolor("#FF1493")
        pen.pensize(3)
        pen.fillcolor("#FF69B4")
        pen.begin_fill()
        
        for point in points[1:]:
            pen.goto(point)
        
        pen.end_fill()
        
        # 文字
        pen.penup()
        pen.goto(0, -200)
        pen.pencolor("white")
        pen.write("💗 Heartbeat 💗", align="center", font=("Arial", 18, "bold"))
        
        screen.update()
        time.sleep(0.05)
    
    turtle.done()

if __name__ == "__main__":
    import sys
    
    print("=" * 50)
    print("     🎬 抖音风格动态爱心 🎬")
    print("=" * 50)
    print("1. 缩放爱心动画")
    print("2. 粒子爱心效果")
    print("3. 心跳爱心效果")
    print("=" * 50)
    
    choice = input("请选择要运行的效果 (1/2/3): ").strip()
    
    if choice == "1":
        print("正在启动缩放爱心动画...")
        animate_heart()
    elif choice == "2":
        print("正在启动粒子爱心效果...")
        particle_heart()
    elif choice == "3":
        print("正在启动心跳爱心效果...")
        beat_heart()
    else:
        print("选择无效")
