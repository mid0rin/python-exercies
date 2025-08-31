
print('1. Convert cm to size')
print('2. Convert size to cm')
choice = input('Enter 1 or 2: ')
if choice == '1':
    cm = input('Enter your feet length in cm: ')
    size = float(cm)*2-10
    print('Here is your shoe size: ' + str(size))
elif choice == '2':
    size = input('Enter your shoe size: ')
    cm_length = (float(size)+10)/2
    print('Here is your shoe length in cm: ' + str(cm_length))

else:
    print('Error: select correct option')    
