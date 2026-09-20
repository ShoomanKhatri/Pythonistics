# 5 ko factorial 
# 5*4*3*2*1=120
def fact(n):
    if n==0:
        return 1   //base case 

        
    return n *fact(n-1)

print(fact(5))
