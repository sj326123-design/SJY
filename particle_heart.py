import turtle
import math
import random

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

def particle_heart():
    """
    粒子爱心效果（抖音风格）
    爱心由粒子组成，粒子飘落产生唯美的烟火效果
    """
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

if __name__ == "__main__":
    import time
    print("=" * 50)
    print("     ✨ 粒子爱心效果 ✨")
    print("=" * 50)
    print("启动粒子爱心动画...")
    print("窗口将在30秒后自动关闭")
    print("=" * 50)
    particle_heart()
