big = 1024        # 最多有多少个数，改这里
n = 1             # 现在有几个数
steps = 1         # 对半找最多要几步

while n <= big:
    print(n, "个数：一个一个找", n, "步，对半找", steps, "步")
    n = n * 2
    steps = steps + 1

###########################################
##2 
#################################

# import turtle
# slow = turtle.Turtle()    # 红海龟：一个一个找
# fast = turtle.Turtle()    # 蓝海龟：对半找
# slow.color("red")
# fast.color("blue")
# slow.penup()
# fast.penup()
# slow.goto(-300, -250)
# fast.goto(-300, -250)
# slow.pendown()
# fast.pendown()

# big = 1024        # 最多有多少个数，改这里
# n = 1             # 现在有几个数
# steps = 1         # 对半找最多要几步

# while n <= big:
#     print(n, "个数：一个一个找", n, "步，对半找", steps, "步")
#     x = n / big * 550 - 300
#     slow.goto(x, n / big * 500 - 250)
#     fast.goto(x, steps / big * 500 - 250)
#     if n == big:
#         slow.write(n, font=("Microsoft YaHei", 16, "bold"))
#         fast.write(steps, font=("Microsoft YaHei", 16, "bold"))
#     n = n * 2
#     steps = steps + 1

# turtle.done()


############################################3
# one more Thing
########################################33#
# import turtle
# slow = turtle.Turtle()    # 红海龟：一个一个找
# fast = turtle.Turtle()    # 蓝海龟：对半找
# slow.color("red")
# fast.color("blue")
# slow.penup()
# fast.penup()
# slow.goto(-300, -250)
# fast.goto(-300, -250)
# slow.pendown()
# fast.pendown()

# big = 1024        # 最多有多少个数，改这里
# n = 1             # 现在有几个数
# steps = 1         # 对半找最多要几步

# # ---- 新加：画坐标轴 ----
# axis = turtle.Turtle()    # 第三只海龟，专门画坐标轴
# axis.hideturtle()
# axis.speed(0)
# axis.penup()
# axis.goto(-300, 270)      # 竖轴顶端
# axis.pendown()
# axis.goto(-300, -250)     # 往下画到原点
# axis.goto(280, -250)      # 往右画横轴
# axis.penup()
# axis.goto(-250, 255)
# axis.write("步数", font=("Microsoft YaHei", 14, "normal"))
# axis.goto(285, -260)
# axis.write("数量", font=("Microsoft YaHei", 14, "normal"))

# k = 0                     # 刻度，每次走 big 的四分之一
# while k <= big:
#     axis.goto(k / big * 550 - 300, -280)
#     axis.write(k, align="center", font=("Microsoft YaHei", 11, "normal"))
#     axis.goto(-294, k / big * 500 - 258)
#     axis.write(k, align="left", font=("Microsoft YaHei", 11, "normal"))
#     k = k + big // 4
# # ---- 坐标轴画完 ----

# while n <= big:
#     print(n, "个数：一个一个找", n, "步，对半找", steps, "步")
#     x = n / big * 550 - 300
#     slow.goto(x, n / big * 500 - 250)
#     fast.goto(x, steps / big * 500 - 250)
#     if n == big:
#         slow.write(n, font=("Microsoft YaHei", 16, "bold"))
#         fast.write(steps, font=("Microsoft YaHei", 16, "bold"))
#     n = n * 2
#     steps = steps + 1

# turtle.done()