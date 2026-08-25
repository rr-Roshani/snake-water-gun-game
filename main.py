import random
'''
1 for snake
-1 for water
0 for gun
'''

computer=random.choice([0,-1,1])
youStr=input("Enter your choice: ")
youDict={"s":1,"w":-1,"g":0}
reverseDict={1:"snake",-1:"water",0:"gun"}
you=youDict[youStr]
print(f"you chose {reverseDict[you]} and computer chose {reverseDict[computer]  }")
if (you==computer):
    print("It's a tie")
else:
    if(computer==1 and you==-1):
        print("You win")
    elif(computer==-1 and you==0):
        print("You win")
    elif(computer==0 and you==1):
        print("You win")
    elif(computer==1 and you==0):
        print("You lose")
    else:
        print("Something went wrong")    
    
    