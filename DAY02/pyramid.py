def main():
    len = int(input("Enter the length of the pyramid: "))
    pyramid(len)


def pyramid(len):
    """This function is used for printing pyramid pattern with '*'."""
    for i in range(len):
        for j in range(len-i-1):
            print("  ",end="")
        for j in range(2*i+1):
            print("* ",end="")
        print()

main()
    
            