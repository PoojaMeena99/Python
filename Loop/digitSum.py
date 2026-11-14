n = int(input())
digit = n 
add = 0 
while n > 0:
    rem = n//10 
    last = n%10
    n = rem
    add +=last
while add > 9 :
    n = add
print(n, add)




n = int(input())

while n > 9:
    add = 0
    temp = n
    while temp > 0:
        add += temp % 10
        temp //= 10
    n = add

print(n)