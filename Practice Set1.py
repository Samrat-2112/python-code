# Custom  calculator
print('Custom calculator')
a = float(input('Enter first number: '))
b = float(input('Enter second number: '))

# print('Sum of',a,'and',b,'is',a+b)
# print('Substraction of',a,'and',b,'is',a-b)
# print('Multiplication of',a,'and',b,'is',a*b)
# print('Division',a,'by',b,'is',a/b)
# print('Modulus division of',a,'and',b,'is',a%b)
def sum_of(x,y):
    print('Sum of',x,'and',y,'is',x+y)

def diff_of(l,m):
    print('Substraction of',l,'and',m,'is',l-m)

def mul_of(i,j):
    print('Multiplication of',i,'and',j,'is',i*j)

def div_of(p,q):
    print('Division',p,'by',q,'is',p/q)
def modulo_div(e,f):
    print('Modulus division of',a,'and',b,'is',a%b)

sum_of(a,b)
diff_of(a,b)
mul_of(a,b)
div_of(a,b)
modulo_div(a,b)


