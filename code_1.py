from datetime import datetime
user_time = input("Enter the current time(In 24 hr format , eg HH:MM:SS): ")
user_time_obj  = datetime.strptime(user_time,"%H:%M:%S")
#print(user_time_obj)


time_str1 = "12:00:00"
time_obj1 = datetime.strptime(time_str1,"%H:%M:%S")
#print(time_am_pm1)

time_str2 = "16:00:00"
time_obj2 = datetime.strptime(time_str2,"%H:%M:%S")


if user_time_obj <= time_obj1:
 print("Good Morning")

elif user_time_obj > time_obj1 and user_time_obj < time_obj2:
 print("Good Afternoon")

else :
 print("Good Evening")

# Remarks: cannot compared the time using 12 hr format using am or pm