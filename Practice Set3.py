#String Inspector
print('This is a string inspector program')
str_user = input('Enter a sentence and youuu will see a majicccc!!!! \n  ')

y = input("Enter 1 for \"Upper\" case  2 for \"Lower case\" 3 for \"Length of your sentence\"  4 for \"Replacing all white spaces by hypens\"\n")
x = int(y)
match x:
    case 1 :
        print('All letters of your sentence has become into upper case')
        print(str_user.upper())
    case 2:
        print('All letters of your sentence has become into lower case')
        print(str_user.lower())
    case 3:
        print('Length of your sentence is',len(str_user))

    case 4:
        print(str_user.replace(" ","-"))