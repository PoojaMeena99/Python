n = int(input())
i = 0
while i <= n:
    print(i)
    if i*i == n:
        print("Perfect Square")
        break
    else:
        i = i + 1
else:
    print("Not a Perfect Square")