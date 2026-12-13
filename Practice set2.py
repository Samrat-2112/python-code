# Age Calculator
from datetime import datetime
print('AGE CALCULATOR')
dob_str = input('Enter your Date of Birth in the format(DD-MM-YYYY):')

dob_obj = datetime.strptime(dob_str,"%d-%m-%Y")

date_td = datetime.today()



if dob_obj>date_td:
    print('Enter a valid date of birth')
   

else:
  time_delta = date_td-dob_obj

  x = time_delta.days
  y = int(x/365)

  print('You are',y,'years old')
