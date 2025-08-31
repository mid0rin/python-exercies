from datetime import datetime
birth_date = input('Want to know your Zodiac sign? Enter your birthday and I\'ll tell you: (dd/mm, e.g. 25/08)')
birthday_date = datetime.strptime(birth_date, '%d/%m')

if birthday_date.month == 1:
    if birthday_date.day <= 19:
        print('Capricorn')
    else: 
        print('Aquarius')

elif birthday_date.month == 2:
    if birthday_date.day <= 18:
        print('Aquarius')
    else: 
        print('Pisces')

elif birthday_date.month == 3:
    if birthday_date.day <= 20:
        print('Pisces')
    else: 
        print('Aries')

elif birthday_date.month == 4:
    if birthday_date.day <= 19:
        print('Aries')
    else: 
        print('Taurus')

elif birthday_date.month == 5:
    if birthday_date.day <= 20:
        print('Taurus')
    else: 
        print('Gemini')

elif birthday_date.month == 6:
    if birthday_date.day <= 21:
        print('Gemini')
    else: 
        print('Cancer')

elif birthday_date.month == 7:
    if birthday_date.day <= 22:
        print('Cancer')
    else: 
        print('Leo')

elif birthday_date.month == 8:
    if birthday_date.day <= 22:
        print('Leo')
    else: 
        print('Virgo')

elif birthday_date.month == 9:
    if birthday_date.day <= 22:
        print('Virgo')
    else: 
        print('Libra')

elif birthday_date.month == 10:
    if birthday_date.day <= 23:
        print('Libra')
    else: 
        print('Scorpio')   

elif birthday_date.month == 11:
    if birthday_date.day <= 21:
        print('Scorpio')
    else: 
        print('Saggitarius')
elif birthday_date.month == 12:
    if birthday_date.day <= 21:
        print('Saggitarius')
    else: 
        print('Capricorn')       