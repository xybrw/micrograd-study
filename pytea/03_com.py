y = 1.3
while y >= -1.1:
    line = ""
    x = -1.3
    while x <= 1.3:
        if (x*x + y*y - 1) ** 3 - x*x * y*y*y <= 0:
            line = line + "*"
        else:
            line = line + " "
        x = x + 0.05
    print(line)
    y = y - 0.1