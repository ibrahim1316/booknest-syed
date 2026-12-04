def main():
    days = int(input("Enter the number of days: "))
    print(late_fine(days))

def late_fine(days):
    
    """This function returns the total fine by calculating based on days:
        -1)For first 7 days the fine is 2rs/day.
        -2)5rs/day after 7 days.
        -3)Max fine should be 200rs."""
    
    fine=0
    maxFine=200
    if days>=1 and days<=7:
        fine=fine+(days*2)
        return fine
    elif days>7:
        fine=(7*2)+((days-7)*5)
        if fine>200:
            return maxFine
        else:
            return fine
    else:
        return 0

main()