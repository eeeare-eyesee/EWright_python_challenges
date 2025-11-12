number1 = input('Please enter a number:')
number2 = input('Please enter a second number:')
number3 = input('Please enter a third number:')

number1 = int(number1)
number2 = int(number2)
number3 = int(number3)

num_list = ([number1,number2,number3])

def find_max(num_list):
    highest_number = num_list[0]
    for i in num_list: 
        if i > highest_number:
            highest_number =i
    return highest_number

print('Maximum number in list: ',find_max(num_list) )

find_max(num_list)