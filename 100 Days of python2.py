# Python Dictionary
'''
detail = {'name':'Samrat','age':19,'Qualification':'B.Tech','Hobby':'Playing TT'}
print(detail)
print(detail['Qualification'])
print(detail.get('age'))
print(detail.keys())
print(detail.values())
print(detail.items())
'''
# Python Dictionary Methods
'''
data = {'name':'Samrat','age':19,'Qualification':'B.Tech','Hobby':'Playing TT'}

data.update({'height':173})

data.clear()

data.pop('Hobby')

data.popitem()

del data['age']    if key is not provided it will delete the entire dictionary

print(data)
'''
# else in for loop 
'''
for x in range(5):
    print('iteration number {}'.format(x+1))
else:
    print('We are in the else block')
print('We are out now')     
'''
#Exception Handling in python   
'''
try: 
    num = int(input('Enter a number: '))
    print(num)
except:
    print("Enter a valid number")    
'''
# Finally keyword in python
'''
def dict1():
    try:
     d = ['Switzerland','South Africa','Slovenia','New Zealand']
     i = int(input('Enter an index: '))
     print(d[i])
     return 1
    except:
       print('Inalid Input')
       return 0
    finally:
       print('We are studying python') 
     

x = dict1()
print(x)    
'''
# Short Hand If-else
'''
a = 303
b = 3033
print('A') if a > b else print('=') if a == b else print('B')
'''
 
 

      
