def main():
    # Test : 0306406152 , 080442957X , 1234567890 , 123456789X.
    bn = input("Enter the Book Number: ")
    print(is_valid_isbn10(bn))


def is_valid_isbn10(bn):
    
    """ This function return if the given ISBN (International Standard Book Number) is Valid or Not
        by checking 3 conditions(for ISBN10 standards):
        -1)length should be exactly 10
        -2)first 9 characters should be within 0-9 and last character should be either 0-9 or X
        -3)check should be divisible by 11
        NOTE : Here 'X' can be considered as 10."""

    # length - 10
    if(len(bn)!=10):
        return False
    s1=bn[0:9]
    s2=bn[9]

    # 1-9 charcters should be 0-9 and last 10th character should be either 0-9 or X
    for c in s1:
        if not c.isnumeric():
           return False
        
    if not (s2.isnumeric() or s2=='X'):
        return False

    # checksum should be deivisible by 11
    # checksum -- multiply the digit with the position and consider 'X' as 10
    sum=0
    for i in range(1,11):
        if(bn[i-1]=='X'):
            sum=sum+(10*i)
        else:
            sum=sum+(int(bn[i-1])*i)
    if sum % 11 != 0:
        return False

    return True

main()