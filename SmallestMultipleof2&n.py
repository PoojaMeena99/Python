A = int(input())
i = 1
while i<=A*A:
    if i%2 == 0 and i%A == 0:
        print(i)
        break
    else:
        i+=1
    
    