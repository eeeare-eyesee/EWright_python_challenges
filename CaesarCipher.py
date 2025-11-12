message_text = input("Enter a message to encrypt:")
num= input("Enter a number to shift:")
shift= int(num)
def caesar_cipher(message_text,shift):
    shift = shift %26
    new_string= ''
    for i in message_text:
        if i.isalpha():
            start =ord('A') if i.isupper() else ord('a')
            encrypt = (ord(i) - start + shift) %26
            new_string+= chr(start+encrypt)
        else:
            new_string += i
    print(new_string)
    return new_string


caesar_cipher(message_text,shift)




