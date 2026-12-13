# To print perfect numbers between 1 to 1000 
# Perfect number - The sum of divisors(excluding the number) of given number is equal to the number itself 
# First of all we will check the given number is perfect or not 
# print('Check whether a number is perfect or not' )
# x = int(input("Enter a number:"))
print('To print perfect numbers between 1 to n')
n = int(input('Enter the value of n:'))
for i in range(1,n+1):
  sum_of_div = 0
  for j in range(1,i):
    if i%j == 0:
        sum_of_div = sum_of_div + j
  if sum_of_div == i:
   print(i) 


               