myNum = input("Please enter a number:")
myNumInt = int(myNum)

def is_prime(myNumInt):

    if myNumInt < 2:
        print('This is not a prime number.')
        return 
        
    for x in range(2,myNumInt):
        if myNumInt % x==0:
            print('This is not a prime number.')
            return 

    print('This is a prime number.')      
    return 
    

is_prime(myNumInt)

    






