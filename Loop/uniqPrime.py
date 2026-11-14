# n= int(input())
# arr=[]
# i = 2
# while i*i<=n:
#     if n%i == 0:
#         n=n//i
#     arr.append(i)
#     print(i,"i")
#     i = i + 1
# print(arr)




n = int(input())
arr = []
i = 2
while i * i <= n:
    if n % i == 0:
        arr.append(i)
        while n % i == 0:
            n = n // i
    i = i + 1
if n > 1:
    arr.append(n)
print(*arr)