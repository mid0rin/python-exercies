height = input('Enter your height (cm): ')
weight = input('Enter your weight (kg): ')
height_m = int(height)/100

bmi = int(weight)/(float(height_m)*float(height_m))

print('Your BMI is: ' + str(int(bmi)))