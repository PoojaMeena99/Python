# print("hello")

n = int(input())
r = n*10
sum = 0 
while r>0:
    print(r)
    r = r//10
    sum += r%10
    print(sum,r)


