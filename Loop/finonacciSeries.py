n = int(input())
i = 0 
prev = 0
next = 1
add = 0
print(prev)
print(next)
while i<n-2:
    add = prev+next 
    print(add)
    prev = next 
    next = add
    i = i +1
    
    