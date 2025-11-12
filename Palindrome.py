user_string3=input('Please Enter a String:').lower().replace(" ","")
def is_palindrome(user_string3):
    user_string3_reversed = user_string3[::-1]
    print(user_string3)
    print(user_string3_reversed)
    if user_string3 == user_string3_reversed:
        print('Yes, this is a Palindrome.')
    else:
        print('This is NOT a Palindrome.')

is_palindrome(user_string3)