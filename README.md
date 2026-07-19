import turtle

# 设置画笔
t = turtle.Turtle()
t.color('red', 'pink')  # 画笔颜色和填充颜色
t.speed(2)

# 开始填充
t.begin_fill()

# 画爱心形状
t.left(140)
t.forward(180)
t.circle(-90, 200)
t.left(120)
t.circle(-90, 200)
t.forward(180)

# 结束填充
t.end_fill()

# 隐藏画笔
t.hideturtle()

# 保持窗口打开
turtle.done()
