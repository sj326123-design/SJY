import turtle
import math
import time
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

def get_rainbow_color(hue):
    """
    根据hue值返回彩虹颜色（0-1范围）
    """
    # RGB色相环
    colors = [
        "#FF0000",  # 红
        "#FF7F00",  # 橙
        "#FFFF00",  # 黄
        "#00FF00",  # 绿
        "#0000FF",  # 蓝
        "#4B0082",  # 靛
        "#9400D3",  # 紫
    ]
    idx = int((hue % 1.0) * len(colors))
    return colors[idx % len(colors)]

def draw_stars(screen, count=100):
    """
    绘制星星背景
    """
    star_pen = turtle.Turtle()
    star_pen.hideturtle()
    star_pen.speed(0)
    
    stars = []
    for _ in range(count):
        x = random.randint(-400, 400)
        y = random.randint(-400, 400)
        size = random.uniform(1, 3)
        stars.append({
            'x': x, 'y': y,
            'size': size,
            'brightness': random.randint(50, 255)
        })
    
    return star_pen, stars

def update_stars(star_pen, stars, frame):
    """
    更新星星闪烁效果
    """
    for star in stars:
        # 闪烁效果
        brightness = 100 + int(150 * math.sin(frame * 0.05 + star['x']))
        star_pen.penup()
        star_pen.goto(star['x'], star['y'])
        
        # 转换亮度到颜色
        hex_bright = hex(brightness)[2:].zfill(2)
        star_pen.pencolor(f"#{hex_bright}{hex_bright}{hex_bright}")
        star_pen.pensize(star['size'])
        star_pen.dot()

def ultra_particle_heart():
    """
    超豪华粒子爱心效果 - 彩虹 + 旋转 + 背景星星 + 音乐节奏
    """
    screen = turtle.Screen()
    screen.setup(width=1200, height=1000)
    screen.bgcolor("#0a0e27")  # 深蓝夜空
    screen.title("✨ 超级豪华爱心 ✨ - 按Q退出")
    screen.tracer(0)
    
    # 初始化星星背景
    star_pen, stars = draw_stars(screen, count=150)
    
    particles = []
    
    # 生成爱心轮廓点
    heart_points = draw_heart(None, size=20)
    
    # 在爱心轮廓上生成初始粒子
    for point in heart_points:
        for _ in range(5):  # 每个点生成5个粒子
            x = point[0] + random.uniform(-5, 5)
            y = point[1] + random.uniform(-5, 5)
            vx = random.uniform(-2, 2)
            vy = random.uniform(-2, 2)
            angle = random.uniform(0, 2 * math.pi)
            particles.append({
                'x': x, 'y': y,
                'vx': vx, 'vy': vy,
                'color': random.choice(["#FF1493", "#FF69B4", "#FF0000", "#FFB6C1", "#FFD700", "#FF69B4"]),
                'life': 100,
                'birth_time': 0,
                'hue': random.random()
            })
    
    pen = turtle.Turtle()
    pen.hideturtle()
    pen.speed(0)
    
    # 音乐节奏心跳（模拟鼓点）
    heartbeat_pattern = [1.0, 0.3, 0.8, 0.2, 1.0]
    
    # 动画循环
    for frame in range(600):
        screen.clear()
        screen.bgcolor("#0a0e27")
        
        # 绘制星星背景
        update_stars(star_pen, stars, frame)
        
        # 旋转角度
        rotation_angle = frame * 2
        
        # 音乐节奏（心跳感）
        beat_idx = (frame // 30) % len(heartbeat_pattern)
        beat_intensity = heartbeat_pattern[beat_idx]
        if frame % 30 < 5:
            beat_intensity += 0.3 * (1 - (frame % 30) / 5)
        
        # 更新粒子
        for particle in particles:
            # 更新位置
            particle['x'] += particle['vx'] * beat_intensity
            particle['y'] += particle['vy'] * beat_intensity
            
            # 重力效果
            particle['vy'] -= 0.15
            
            # 旋转（绕中心旋转）
            dist = math.sqrt(particle['x'] ** 2 + particle['y'] ** 2)
            angle = math.atan2(particle['y'], particle['x'])
            new_angle = angle + math.radians(rotation_angle)
            
            rotate_x = dist * math.cos(new_angle)
            rotate_y = dist * math.sin(new_angle)
            
            # 绘制粒子
            pen.penup()
            pen.goto(rotate_x, rotate_y)
            
            # 彩虹颜色变化
            particle['hue'] += 0.005
            rainbow_color = get_rainbow_color(particle['hue'] + frame * 0.01)
            pen.pencolor(rainbow_color)
            pen.pensize(4)
            
            # 光晕效果（小圈）
            pen.pensize(1)
            for r in range(3, 10, 2):
                pen.penup()
                pen.goto(rotate_x + r, rotate_y)
                pen.pendown()
                for angle in range(0, 361, 30):
                    rad = math.radians(angle)
                    pen.goto(rotate_x + r * math.cos(rad), rotate_y + r * math.sin(rad))
            
            pen.penup()
            pen.goto(rotate_x, rotate_y)
            pen.pencolor(rainbow_color)
            pen.pensize(3)
            pen.dot()
            
            # 生命值减少
            particle['life'] -= 1
        
        # 移除已死亡的粒子，添加新粒子
        particles = [p for p in particles if p['life'] > 0]
        
        # 定期添加新粒子（节奏感）
        if frame % 2 == 0:
            idx = random.randint(0, len(heart_points) - 1)
            point = heart_points[idx]
            particles.append({
                'x': point[0] + random.uniform(-5, 5),
                'y': point[1] + random.uniform(-5, 5),
                'vx': random.uniform(-2, 2),
                'vy': random.uniform(-2, 2),
                'color': random.choice(["#FF1493", "#FF69B4", "#FF0000", "#FFB6C1", "#FFD700", "#00FFFF"]),
                'life': 120,
                'birth_time': frame,
                'hue': random.random()
            })
        
        # 添加华丽文字和音乐节奏指示器
        pen.penup()
        pen.goto(0, -300)
        pen.pencolor("#00FFFF")
        beat_symbol = "💗 " * int(beat_intensity * 3)
        pen.write(f"{beat_symbol}✨ Forever Glowing Love ✨ {beat_symbol}", 
                 align="center", font=("Arial", 20, "bold"))
        
        # 帧数计数器
        pen.penup()
        pen.goto(-550, 450)
        pen.pencolor("#FFFFFF")
        pen.write(f"Frame: {frame} | Particles: {len(particles)}", 
                 font=("Arial", 12, "normal"))
        
        screen.update()
        time.sleep(0.03)
    
    pen.penup()
    pen.goto(0, 0)
    pen.pencolor("white")
    pen.write("✨ THE END ✨", align="center", font=("Arial", 30, "bold"))
    screen.update()
    time.sleep(2)
    turtle.done()

def rotating_rainbow_heart():
    """
    旋转彩虹爱心效果
    """
    screen = turtle.Screen()
    screen.setup(width=1000, height=1000)
    screen.bgcolor("black")
    screen.title("🌈 旋转彩虹爱心 🌈")
    screen.tracer(0)
    
    pen = turtle.Turtle()
    pen.hideturtle()
    pen.speed(0)
    
    rainbow_colors = [
        "#FF0000", "#FF7F00", "#FFFF00", "#00FF00",
        "#0000FF", "#4B0082", "#9400D3"
    ]
    
    for frame in range(360):
        screen.clear()
        screen.bgcolor("black")
        
        rotation = frame * 2
        scale = 15 + 2 * math.sin(frame * 0.02)
        
        points = draw_heart(None, size=scale)
        
        for layer in range(7):
            # 旋转每一层
            rotated_points = []
            for x, y in points:
                dist = math.sqrt(x**2 + y**2)
                angle = math.atan2(y, x) + math.radians(rotation + layer * 10)
                new_x = dist * math.cos(angle)
                new_y = dist * math.sin(angle)
                rotated_points.append((new_x, new_y))
            
            color = rainbow_colors[layer % len(rainbow_colors)]
            pen.penup()
            pen.goto(rotated_points[0])
            pen.pendown()
            pen.pencolor(color)
            pen.pensize(2)
            
            for point in rotated_points[1:]:
                pen.goto(point)
        
        # 文字
        pen.penup()
        pen.goto(0, -250)
        pen.pencolor("white")
        pen.write("🌈 Rainbow Love 🌈", align="center", font=("Arial", 24, "bold"))
        
        screen.update()
        time.sleep(0.05)
    
    turtle.done()

if __name__ == "__main__":
    import sys
    
    print("=" * 60)
    print("     🎬✨ 超豪华爱心特效集合 ✨🎬")
    print("=" * 60)
    print("1. 🌟 超豪华粒子爱心 (彩虹+旋转+星星+节奏)")
    print("2. 🌈 旋转彩虹爱心")
    print("=" * 60)
    
    choice = input("请选择要运行的效果 (1/2): ").strip()
    
    if choice == "1":
        print("正在启动超豪华粒子爱心效果...")
        print("(这会很华丽...准备好被闪瞎眼吧!) 💫")
        ultra_particle_heart()
    elif choice == "2":
        print("正在启动旋转彩虹爱心...")
        rotating_rainbow_heart()
    else:
        print("选择无效")
