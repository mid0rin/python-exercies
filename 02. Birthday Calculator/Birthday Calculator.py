from datetime import datetime, timedelta

birthday = input('When is your birthday (e.g. Jan-01-2025)? ')

birthday_date = datetime.strptime(birthday, '%b-%d-%Y')

print('Birthday: ' + birthday_date.strftime('%y%m%d'))

current_date = datetime.now()
current_year = current_date.year
birthday_year = birthday_date.year

age = current_year - birthday_year

print('Your age: ' + str(age))


target_age =  input ('Calculate year at specified age. Enter age: ')
year_at_age = birthday_year + int(target_age)
print('Here is year at that age: ' + str(year_at_age))



diff = input('Calculate days after the birthday. Enter difference in days: ')
diff_days = timedelta(days=int(diff)) 
diff_days_after_bday = birthday_date + diff_days
print(diff + ' days after your birthday is: ' + diff_days_after_bday.strftime('%d/%m, %Y %a'))


days_since_bday = current_date - birthday_date
print('Today is ' + str(days_since_bday.days) + ' days since your birthday.')

first_day_of_birthyear = datetime.strptime(str(birthday_year) +'/01/01', '%Y/%m/%d')
day_of_year_to_bday = birthday_date - first_day_of_birthyear
print('Your birthday was ' + str(day_of_year_to_bday.days) + ' days of the birth year')