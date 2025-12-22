Name = input('Please enter your name: ')
StuID = input('Please enter your Student ID: ')
number1 = int(input('Please enter a whole number: '))
number2 = int(input('Please enter a second whole number: '))
num1 = 10
num2 = 5
print(f'The result of {num1} times {num2} is: {num1 * num2:,.2f}')
print(f'The result of {num1} divided by {num2} is: {num1 / num2:,.2f}')
print(f'The result of {num1} plus {num2} is: {num1 + num2:,.2f}')
if num1 > num2:
    print('Number 1 is larger than Number 2')
elif num1 < num2:
    print("Number 2 is larger")
print({Name})
print({StuID})
