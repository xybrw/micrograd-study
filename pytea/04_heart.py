# n = 10

# while n > 0:

#     print(n*"1",(11-n)*"0")  
#     n = n - 1

#####################
###等边三角形######
###################

# n = 1
# while n <= 5:
#     print(" " * (5 - n) + "*" * (2 * n - 1))
#     n = n + 1

# ######菱形钻石
# n = 4
# while n >= 1:
#     print(" " * (5 - n) + "*" * (2 * n - 1))
#     n = n - 1

########
###圆形图案
########

# y = 6
# while y >= -6:
#     line = ""
#     x = -6
#     while x <= 6:
#         if x * x + y * y <= 25:
#             line = line + "**"
#         else:
#             line = line + "  "
#         x = x + 1
#     print(line)
#     y = y - 1


# y = 6
# while y >= -10:
#     line = ""
#     x = -11
#     while x <= 11:
#         left = (x + 5) * (x + 5) + y * y <= 25     # 在左边的圆里吗？
#         right = (x - 5) * (x - 5) + y * y <= 25    # 在右边的圆里吗？
#         tri = y <= 0 and x <= y + 10 and -x <= y + 10   # 在下面的三角形里吗？
#         if left or right or tri:
#             line = line + "**"
#         else:
#             line = line + "  "
#         x = x + 1
#     print(line)
#     y = y - 1



#####################
###心形图案
#####################

# y = 1.3
# while y >= -1.1:
#     line = ""
#     x = -1.3
#     while x <= 1.3:
#         if (x*x + y*y - 1) ** 3 - x*x * y*y*y <= 0:
#             line = line + "*"
#         else:
#             line = line + " "
#         x = x + 0.05
#     print(line)
#     y = y - 0.1

######################
###棋盘图案
######################

# row = 0
# while row < 8:
#     line = ""
#     col = 0
#     while col < 8:
#         if (row + col) % 2 == 0:
#             line = line + "■"
#         else:
#             line = line + "□"
#         col = col + 1
#     print(line)
#     row = row + 1


# import time

# pos = 0
# step = 1
# count = 0
# while count < 100:
#     print(" " * pos + "O" + " " * (30 - pos), end="\r")
#     time.sleep(0.05)
#     pos = pos + step
#     if pos == 30 or pos == 0:
#         step = -step
#     count = count + 1
# print()




# import time
# import os

# s = 5            # 心的大小：5 是大心，4 是小心
# beat = 0
# while beat < 10:
#     os.system("cls" if os.name == "nt" else "clear")   # 擦黑板
#     k = s / 5                    # 缩放比例：大心 1.0，小心 0.8
#     y = 1.3
#     while y >= -1.3:
#         line = ""
#         x = -1.3
#         while x <= 1.3:
#             X = x / k            # 把格子坐标缩放一下，再放进公式
#             Y = y / k
#             if (X*X + Y*Y - 1) ** 3 - X*X * Y*Y*Y <= 0:
#                 line = line + "*"
#             else:
#                 line = line + " "
#             x = x + 0.05
#         print(line)
#         y = y - 0.1
#     time.sleep(0.4)              # 停一下，让眼睛看到这一帧
#     if s == 5:                   # 大了就变小，小了就变大
#         s = 4
#     else:
#         s = 5
#     beat = beat + 1

# import time
# import os
# import math

# angle = 0                      # 转了多少度
# while angle < 720:             # 转两圈
#     os.system("cls" if os.name == "nt" else "clear")   # 擦黑板
#     k = math.cos(math.radians(angle))   # 正面 1，侧面 0，背面 -1
#     y = 1.3
#     while y >= -1.3:
#         line = ""
#         x = -1.3
#         while x <= 1.3:
#             if abs(k) < 0.05:          # 正好侧着：只剩一条细线
#                 if abs(x) < 0.03 and y <= 1.0 and y >= -1.0:
#                     line = line + "|"
#                 else:
#                     line = line + " "
#             else:
#                 X = x / k              # 横向压扁
#                 if (X*X + y*y - 1) ** 3 - X*X * y*y*y <= 0:
#                     if k > 0:
#                         line = line + "*"   # 正面
#                     else:
#                         line = line + "#"   # 背面
#                 else:
#                     line = line + " "
#             x = x + 0.05
#         print(line)
#         y = y - 0.1
#     time.sleep(0.08)
#     angle = angle + 15