
user_string=input("Please enter a string:")
def reverse_string(user_string):
    user_string = user_string[::-1]
    print(user_string)

reverse_string(user_string)

user_string2=input('Please Enter a second String:')
def reverse_string2(user_string2):
    for i in range(len(user_string2)):
        print(user_string2[-(i+1)])

reverse_string2(user_string2)


