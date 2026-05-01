def bingbao(x):
    cnt = 0
    while(x != 1):
        cnt += 1
        if x % 2 == 0:
            x //= 2
        else: x = x * 3 + 1

    return cnt

print(bingbao(12))
