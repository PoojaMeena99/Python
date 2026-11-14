n = int(input())
s = 0
p = ""
while n > 0 :
    s = n % 10 
    p += str(s) 
    n = n // 10
m = (int(p))
print(type(m))

