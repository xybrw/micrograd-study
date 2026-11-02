def print_heart_dynamic():
    """
    使用 while 循环动态计算并打印心形。
    """
    width = 17          # 心形最大宽度
    top_rows = 2        # 上半部分两行凸起
    total_rows = 12     # 总行数

    row = 0
    while row < total_rows:
        # 计算每行左右两侧的空格数和星号数
        if row < top_rows:
            # 上半部分：两个凸起
            left_pad = 1
            mid_gap = 3
            star = 5
            line = " " * left_pad + "*" * star + " " * mid_gap + "*" * star
        else:
            # 下半部分：逐渐收窄的倒三角
            # 行号从 top_rows 开始重新计数
            t = row - top_rows          # 0,1,2,...
            left_pad = 1 + t            # 左边空格逐渐增多
            star = width - 2 * left_pad # 星号逐渐减少
            if star <= 0:
                break
            line = " " * left_pad + "*" * star
        print(line)
        row += 1


if __name__ == "__main__":
    print_heart_dynamic()