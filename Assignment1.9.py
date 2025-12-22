Name = input('Please enter your name: ')
StuID = input('Please enter your Student ID: ')
num1 = int(input('Please enter a whole number: '))
num2 = int(input('Please enter a second whole number: '))
print(f'The result of {num1} times {num2} is: {num1 * num2:,.2f}')
print(f'The result of {num1} divided by {num2} is: {num1 / num2:,.2f}')
print(f'The result of {num1} plus {num2} is: {num1 + num2:,.2f}')
if num1 > num2:
    print('Number 1 is larger than Number 2')
elif num1 < num2:
    print("Number 2 is larger")
print({Name})
print({StuID})

