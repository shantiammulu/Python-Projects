def guessnumber(startrange,endrange):#initially we specify the function for getting start and end range to guess between that range of numbers
    if startrange>endrange:#if the start range is greater than endrange then it is not possible so out=True and prints counldn't guess the number
        return True # we can write as "failure"
    mid=(startrange+endrange)//2#find the mid and based on that we guess the number the mid is floored
    print(f"Is the  number {mid}?(Y/N)")
    user=input().strip()#takes input and removes spaces
    if user in ('Y','y'):
        print("guessed the number successfully")
        return False#this is specified because it helps the driver code to only trigger when game actually fails
    #or we can write the above as return ""
    elif user in ('N','n'):
        print(f"is the number greater than {mid}?(Y/N)")
        user=input().strip()
        if user in ("y","Y"):
            return guessnumber(mid+1,endrange)
        elif user in ("n","N"):
            return guessnumber(startrange,mid-1)
        else:
            print("Invalid input")
            return guessnumber(startrange,endrange)
    else:
        print("invalid Just enter Y or N")
        return guessnumber(startrange,endrange)
    
#driver code#execution part
if __name__=="__main__":#this specifys "run this part only if the file is being run directly,not when imported"
    #the above line will make only the function to be imported 
    #the above line is not required when you will never import the file
    print("Number guessing Game in Python")
    startrange=int(input("Enter the starting range:"))
    endrange=int(input("Enter the ending range:"))
    print(f"Think of any number between {startrange} and {endrange}")
    out=guessnumber(startrange,endrange)
    if out:#or we can write if "failure"
        print("couldn't guess the number.Enter the correct data")