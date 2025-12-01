import random

'''
let Rock {r}= -1
    Paper {p} = 0
    Scissors {s} = 1

'''

computer = random.choice([-1, 0, 1])

youstr= input("Enter your choice(r/p/s) : ")

youDict = {"r": -1, "p": 0, "s": 1}
reverseDict = {-1:"Rock" , 0:"Paper" , 1:"Scissors"}

print(f"computer chose {reverseDict[computer]}")

you = youDict[youstr]

if(computer==you):
    print("It's a tie!")

else:
    if(computer==0 and you==-1):
        print("You lose!")
    elif(computer==0 and you==1):
        print("You win!")
    elif(computer==-1 and you==0):
        print("You win!")
    elif(computer==-1 and you==1):
        print("You lose!")
    elif(computer==1 and you==0):
        print("You lose!")
    elif(computer==1 and you==-1):
        print("You win!")

    else:
        print("something went wrong")