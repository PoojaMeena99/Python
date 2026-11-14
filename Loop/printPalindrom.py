n = int(input())
palindrome = n
p = 0 
while n>0 :
    s = n % 10
    p = p *  10 + s
    n = n // 10
if palindrome == p :
    print("Palindrome")
else :  
    print("Not a Palindrome")
    
    