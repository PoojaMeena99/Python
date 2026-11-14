# m,n = map(int,input().split())
# i = m 
# flag = 0
# if m>n:
#     print("Please enter m small value as compare to n")
# else:
#     while i<=n:
#         c = 0 
#         s = 0
#         digit = i
#         temp = i 
#         num = i 
#         while digit>0:
#             c=c+1
#             digit = digit//10 
#         while temp>0:
#             rem = temp%10
#             s = s + rem**c
#             temp = temp//10
#         if num == s :
#             print(num)
#             flag = 1
#         i = i + 1
#     if flag == 0:
#         print("No Armstrong number exists") 



# n = int(input("Enter a number: "))
# totalPrime = 0
# countPrime = 0 
# i = 2
# while i < n:
#     j = 1
#     countPrime = 0
#     while j <= i:
#         if i % j == 0 :
#             countPrime+=1
#             if countPrime>2:
#                 break
#         j = j + 1
#     if  countPrime == 2 :
#         totalPrime+=1
#     i = i + 1
# print(totalPrime)
    
    
    
    

    