s = int(input())
count = 0
if s > 0:
    print( s % 10,"before")
    s = s % 10
    print(s//10,"after")
    count += 1
    r = s // 10
    print(r,s,"after 2")
print(count)    
