age = input('Enter your age: ')
age = int(age)
if age <= 0 or age >=150:
    print('Please enter REAL age!')
elif age <=2:
    print('You are a baby')
elif age <=5:
    print('You are a toddler')    
elif age <=9:
    print('You are a kid')    
elif age <=18:
    print('You are a teenager')        
elif age <=60:
    print('You are an adult')           
elif age <=150:
    print('You are an elderly person')       