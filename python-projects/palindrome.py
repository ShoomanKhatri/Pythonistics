x = 123

temp=x
rev=0

while( x>0):

    digit = x%10
    rev= rev*10+digit
    x  =  x//10

if(temp==rev):
  print("palindrome")
else:
    print("not palindrome")
# print(x)