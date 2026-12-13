#trying to create a factorial 
f=1
n=int(input('give a no to find the factorial of '))
for x in range(1,n+1):
    f=f*x
print('your factorial of the no is',f)