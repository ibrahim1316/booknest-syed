def main():
    n = int(input("Enter the number of Titles: "))
    size = int(input("Enter the max size of the Title: "))
    list1 = []
    for i in range(n):
        list1.append(input("enter: "))
    result = longerTitle(list1,size)
    for t in result:
        print(t)

def longer_titles(list1,size):
    """ This function return title's list who has more characters than given size"""
    longer = []
    for t in list1:
        if(len(t)>size):
            longer.append(t)
    return longer


main()


