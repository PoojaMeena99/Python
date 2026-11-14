# https://www.codechef.com/START249D?order=desc&sortBy=successful_submissions

Question - 03

t = int(input())
for i in range(t):
    x,y,p = map (int, input().split())
    count = 0
    while x * y < p :
        if x < y :
            x = x+1
        else:
            y = y + 1
        count = count + 1
    print(count)
    


t=int(input())
for i in range(t):
    x,y,p=map(int,input().split())
    c=0
    while x*y<p:
        if (x+1)*y>=(y+1)*x:
            x=x+1
        else:
            y=y+1
        c=c+1
    print(c)



for _ in range(int(input())):
    x, y, p = map(int, input().split())
    if x * y >= p:
        print(0)
        continue
    ans = 1000000
    for i in range(101):
        for j in range(101):
            if (x + i) * (y + j) >= p:
                ans = min(ans, i + j)
    print(ans)
    
    
    
    
