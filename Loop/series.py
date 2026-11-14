n =  int(input())
x = int(input())
add = 0
i = 1
while i<=n:
    multi = (x**i)
    s = multi/i
    add += s
    i = i + 1
print(round(add))