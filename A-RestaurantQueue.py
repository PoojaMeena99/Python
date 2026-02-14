# n = int(input())  
# q = []  

# for i in range(n):
#     query = input().split() 
#     if query[0] == "1":  
#         q.append(int(query[1]))
#     elif query[0] == "2":  
#         if q:
#             print(q[0])
#             q.pop(0)





# n = int(input())
# for i in range(n):
#     s = []
#     query = (input().split())
#     if query[0] == "1":
#         s.append(int(query[1]))
#     elif query[0] == "2":
#         if s:
#             print(s[0],"sssssssssss")
#             s.pop(0)
#         else:
#             print("POOJA")




# a = list(map(int, input().split()))
# arr = []
# i = len(a)-1
# while i >=0:
#     arr.append(a[i])
#     i=i-1
# print(arr)



# a = [int(x) for x in input("Enter integers separated by spaces: ").split()]

# a = list(map(int, input().split()))
# n = len(a)
# arr = []
# i = n - 1 
# while i >= 0:
#     arr += [a[i]] 
#     i -= 1 
# print(arr)





# n = int(input())
# i = 0
# while i < n:
#     print("Hello Pooja")
# i += 1



# n= int(input())
# i = 1
# while i< n:
#     if i%2==0:
#         print(i)
#     i+=1



# n = int(input())
# i = 0 
# sum = 0
# while i < n:
#     if i % 2 != 0:
#         sum = sum + i
#     i += 1
# print(sum)  # Output the sum of odd numbers



# n,m = map(int,input().split())
# i = n
# sum = 0
# while i <= m:
#     sum = sum + i
#     i = i + 1
# print(sum)    
    


# n = int(input())
# i = n
# s = 0
# while i > 0:
#     s+= i%10
#     i=i//10
# print(s)




# n = int(input("Enter a number: "))
# i = 1
# isPerfectSquare = False
# while i * i <= n:
#     if i * i == n:
#         isPerfectSquare = True
#         break
#     i += 1
# if isPerfectSquare:
#     print("Yes")
# else:
#     print("No")




# n = int(input("Enter number: "))
# i = 1
# count = 0

# while i*i < n:
#     if n % i == 0:
#         count = count + 1
#     i = i + 1

# if count == 1:
#     print("Yes")
# else:
#     print("No")




# a,b = map(int,input().split())
# i=1
# while i<3:
#     a=a*b
#     b=a-b
#     i=i+1

# print(a-b)


# n = int(input())
# if n%100>=70:
#     if n%100<80:
#         print("Yes")
#     else:
#         print("no")
# else:
#     print("No")



# a,b,c = map(int,input().split())
# if a+b>c:
#     if a+c>b:
#         if c+b>a:
#             print("Yes")
#         else:
#             print("No")
#     else:
#         print("no")
# else:
#     print("NO")



# n= int(input())
# if ((n//10)%10 ==0):
#     print("Yes")
# else:
#     print("No")



# a,b = map(int,input().split())
# a = a+b
# b = a+b
# a=a+b
# print(a-b)



# a,b,c= map(int,input().split())
# a=2*a
# print(a)
# b=a*a
# print(b)
# c = a+b+c
# print(c)
# if a%3==0:
#     a=a+1
#     print(a,"a")
# else: 
#     print(a+b*c)


# n = 15
# c =0
# while (n==1):                 26 == 1
#     print(c)
# else: 
#     if (n%2 == 0):           46%2 = 23     110          
#         n=n/2                n = 23        n = 110
#         c=c+1                c = 1         c = 2
#     else: 
#         n = 3*n+1        n = 15*3 45+1 = 46    n = 23*3 = 69+1 = 70  n= 70*3+1 = 220  n = 110*3+1 =  330+1 = 331  331*3+1
        
 

print(331*3+1)

print(994%2)
