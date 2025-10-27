'''
#snake water gun game PROJECT

1 for snake
-1 for water 
0 for gun
'''
import random

computer= random.choice([-1, 0, 1])
youstr =input("Enter your choice: ")
youDict={"s":1,"w":-1,"g":0}
reverseDict={1:"snake",-1:"water",0:"Gun"}

you=youDict[youstr]

print(f"you chose{reverseDict[you]}\ncomputer chose{reverseDict[computer]}")

## computer::you ##
if(computer==you):
    print("It's a draw!!")
else:    
    #water::snake
    if(computer==-1 and you==1):
        print("Congrates Subhash, you win!")

    #water::gun
    elif(computer==-1 and you==0):
        print("Oops Subhash,you Lose!")

    #snake::water
    elif(computer==1 and you==-1):
        print("Oops Subhash,you Lose!")

    #snake::gun
    elif(computer==1 and you==0):
        print("Congrates Subhash, you win!")

    #snake::water
    elif(computer==1 and you==-1):
        print("Oops Subhash,you Lose!")

    #snake::gun
    elif(computer==1 and you==0):
        print("Congrates Subhash, you win!")
    else:
        print("somthing went wrong")    



