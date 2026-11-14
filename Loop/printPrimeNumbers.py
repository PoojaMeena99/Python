n = int(input())
prime = 1 
i = 2
while i <= n:
    if n % i == 0:
        prime +=1
        if prime > 2:
            print("Not a Prime Number")
            break
    i += 1
else:    
    if prime == 2:
        print("Prime Number")
    else:
        print("Not a Prime Number")