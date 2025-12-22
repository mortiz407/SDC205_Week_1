# information to get date and time stamp
from datetime import datetime
# Asking user to input Student ID
StuID = input('Enter Student ID: ')
# Asking user to input age
Age = int(input('Enter your age: '))
# Display Student ID
print(StuID)
# Display age plus 5
print(f'Your age in 5 years: {Age + 5}')
# Display age times 2
print(f'Your age double: {Age * 2}')
# Getting date and time
current_time = datetime.now()
# Display date and time
print(current_time)
