num = 7          # 想让灯泡表示的数，改这里
value = 16        # 最左边那盏灯值多少

while value >= 1:
    if num >= value:
        print(value, "号灯：开 1")
        num = num - value
    else:
        print(value, "号灯：关 0")
    value = value // 2

print("剩下：", num)

# import turtle
# t = turtle.Turtle()
# t.hideturtle()
# t.penup()

# letter = "a"        # 想让灯泡表示的字符，改这里
# num = ord(letter)   # 查 ASCII 密码本：这个字符是几号
# value = 64          # 最左边那盏灯值多少（一共 7 盏）
# x = -270            # 第一盏灯的位置

# t.goto(-150, 110)
# t.write(letter, font=("Microsoft YaHei", 40, "bold"))
# t.goto(0, 110)
# t.write(num, font=("Microsoft YaHei", 40, "bold"))

# while value >= 1:
#     t.goto(x, 0)
#     if num >= value:
#         t.dot(70, "gold")
#         t.write(1, align="center", font=("Microsoft YaHei", 18, "bold"))
#         print(value, "号灯：开 1")
#         num = num - value
#     else:
#         t.dot(70, "lightgray")
#         t.write(0, align="center", font=("Microsoft YaHei", 18, "bold"))
#         print(value, "号灯：关 0")
#     t.goto(x, -80)
#     t.write(value, align="center", font=("Microsoft YaHei", 18))
#     x = x + 90
#     value = value // 2

# print("剩下：", num)
# turtle.done()