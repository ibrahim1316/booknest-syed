import csv

def main():
    members=[
        ["name","email","overdue_books"],
        ["ibrahim","ibrahim@gmail.com",1],
        ["harsha","ibrahim@gmail.com",0],
        ["ismail","ibrahim@gmail.com",2],
        ["sabir","ibrahim@gmail.com",0],
        ["irfan","ibrahim@gmail.com",3]   
    ]
    write_to_csv(members)
    result=read_from_csv()
    print(result)

def write_to_csv(members):
    """This function writes the data into the csv file."""
    with open("members.csv","w",newline="") as file:
        writer=csv.writer(file)
        writer.writerows(members)

def read_from_csv():
    """This function reads the data from csv file and return the list of members with overdue books"""
    try:
        result={}
        with open("members.csv","r") as file:
                reader=csv.reader(file)
                next(reader)#Skips first row
        
                for member in reader:
                    if int(member[2])>0:
                        result[member[0]]=member[2]
                    else:
                        continue
        return result
    except FileNotFoundError:
        print("File not found")
        return {}

main()
