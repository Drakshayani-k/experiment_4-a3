#24331A05D4
#Palindrome
num=int(input("Enter a number:"))
org=num
rev=0
while(num>0):
    dig=num%10
    rev=rev*10+dig
    num//=10
if(org==rev):
    print(org,"is a palindrome")
else:
    print(org,"is not a palindrome")