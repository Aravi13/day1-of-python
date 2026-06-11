n=int(input())
x=0
n1=n
while n!=0:
    last_digit=n%10
    x=x*10+last_digit
    n=n//10
if(x==n1):
    print("palindrome")
else:
    print("not a palindrome")