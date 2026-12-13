#match case 
'''
age = int(input("Enter your age: "))
match age:
    case age if age<18:
        print("You are not eligible to cast vote")

    case age if age>=18:
        print("you are eligible to cast vote")
'''
# For loop 
'''
name ="Samrat" 
for i in name :
 print(i,end=", " )        

colors = ["Green","Red","Blue","Purple"] 
for x in colors:
 
 print(x)
 for i in x:
  print(i)
  '''
# for x in range(20,0,-3):
#     print(x)

# Break and continue statment 
'''
for i in range(12):
    print("5 x",i,"=",5*i)
    if i==10:
        break
print("It is out of the loop")    
'''
'''
for i in range(12):
   
    if i==5:
        print("It is out of the iteration")
        continue
    print("5 x",i,"=",5*i)        
'''
# Do while emulation 
'''
i=0
while True:
    print(i+1)
    i=i+1
    if i==15:
        break
'''
# Function agrument and default type  
# Default argumrnt 
'''
def name_call(x='Wang chuqin'):
    print("Hello my name is",x)

name_call()
'''
# keyword argument
'''
def avg(a,b):
    print('Average of',a,'and',b,'is',(a+b)/2)

avg(b=25,a=75)
'''
#Variable length argument

# 1) Arbitrary argument
'''
def avg(*numbers):
    sum = 0
    for i in numbers:
       sum = sum + i 
    print('Average of given numbers is:',sum/len(numbers))  

avg(3,4,4,5)           
'''
# 2) Keyword arbitrary argument
'''
def names(**names):
    print('Missile Man of India is:',names["fname"],names["mname"],names["lname"])
names(fname = 'Dr.APJ',mname = "Abdul",lname ='kalam' )
'''

# Return Statement
'''
def name(fname,mname,lname):
    return "Hello, "+fname+" "+mname+" "+lname
print(name('James','Buchanan','Barnes'))
'''
# Lists
names = ['wang chuqin','ma long' ,'miwa' ,'tomokazu','vladimir siderenko',245,456]
'''
print(names[0:])
print(names[-7:])
'''
# comprehensive list
'''
animals = ['cow','dog','cat','horse','lion','tiger']
animal_withO = [x for x in animals if 'o' in x]
print(animal_withO)
'''
# Manipulating tuples
'''
countries = ('Russia','China','Astana','Indonesia')
temp = list(countries)
temp.append('India')
temp.pop(3)                    # removes the item at the given index 
temp[1] = 'South Africa'
countries = tuple(temp)
print(countries)
'''
#import this # Zene of python

# string formatting in python (f-string)
"""
intro = 'My name is {name},what\'s your name'
print(intro.format(name = 'Sora' ))

print('Your Introduction')
name = 'Sora'
age = '19'
nationality = 'Japan'
profession = 'playing table tennis' 
print(f'''My name is {name}.
I\'m {age} years old.
I live in {nationality}.
My profession is {profession}''')

"""
# Docstring 
"""
def average(x,y,z):
    ''' Takes three numbers as input , calculates their sum and divide it by 3 '''
    avg = (x+y+z)/3
    print('Average of',x,y,z,'is',avg)
average(34,56,67)   
print(average.__doc__) 
"""
# Recursive Function 
'''
print('Factorial of a number')
def factorial(n):
    if n==1 or n==0:
        return 1
    else :
        return n*factorial(n-1)

x = int(input('Enter a number: '))
print('Your number:',x)
print('Factorial of',x,'is',factorial(x))    '''

#print("Fibonacci series upto nth term")
'''
def fibo_series(n):
    if n==1 or n==0:
        return 0
    elif n==2:
        return 1
    else:
        return fibo_series(n-1) + fibo_series(n-2)

x = int(input('Enter the term:'))
if x == 1:
    print('1st term of fibonacci series is',fibo_series(x))
elif x==2:   
    print('2nd term of fibonacci series is',fibo_series(x)) 

else :
    print(x,'th term of fibonacci series is:',fibo_series(x))
x = int(input('Enter number of terms upto which you want fibonacci series:'))
for x in range(1,x+1):
    print(fibo_series(x))
'''
# python sets
'''
players = {'sora','hugo',15,56.678,True,'sora'}
print(players)
for x in players:
    print(x)
    '''
# Set methods in python 
# union and intersection 

'''
cities1= {'Delhi','Mumbai','kolkata','Chennai'}
print(cities1)
cities2= {'Bhopal','Patna','Delhi','Bangalore'}
cities3= cities1.union(cities2)
print(cities3)
cities1.update(cities2)
print(cities1)'''

# intersection and intersection_update

'''
players1 = {'sora','Miwa','Tomo','Ma long'}
players2 = {'Tomo','Ma long','chuqin','gauzy'}
players = players1.intersection(players2)
print(players)
players1.intersection_update(players2)
print(players1)
'''

# symmetric_difference and symmetric_difference_update
'''

a = {23,34,45,56,78}
b = {45,56,18,99,108}
c = a.symmetric_difference(b)
print(c)
a.symmetric_difference_update(b)
print(a)
'''
# differnce and difference_update
'''
a = {12,23,45,98,51} 
b = {98,51,38,56,67}
c = a.difference(b)
print(c)
a.difference_update(b)
print(a)
'''
# Set Methods
'''
a = {'apple','mango','guava','lichi','avacado'}
b = {'mango','lichi'}
c = {'banana','pomegranate','orange'}
print(a.isdisjoint(b))
print(a.isdisjoint(c))
print(a.issuperset(b))
print(a.issuperset(c))
print(b.issubset(a))


print(a.remove('guava'))  # entering watermelon into the remove function will give an error but not when using discard() function
print(a)


d = a.pop()
print(d)
print(a)


clear and del , del is only a keyword
a.clear()
print(a)
del a 

check if item is present or not

if 'mango' in a:
    print('yes, mango is present')
else:
    print('no, mango is not present')
 '''   