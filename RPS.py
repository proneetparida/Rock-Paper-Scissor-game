import sys
import random
from enum import Enum

class RPS(Enum):
    ROCK = 1
    PAPER = 2
    SCISSOR = 3

print(".....ROCK PAPER SCISSOR.....")
playerchoice = input("Enter\nFor ROCK 1\nFor PAPER 2\nFor SCISSOR 3\n\n")
player =int(playerchoice)

if player<1 or player>3:
    sys.exit("chose 1 2 or 3")

computer = random.choice([1,2,3])

print("You chose "+str(RPS(player).replace("RPS." , '')))
print("Python chgose " + str(RPS(computer).replace("RPS." , '')))

if player==computer:
    print("😲 Tie Match!")
elif player==1 and computer==3:
    print("🎉 You Win!")
elif player==2 and computer==1:
    print("🎉 You Win!")
elif player==3 and computer==2:
    print("🎉 You Win!")
else:
    print("🐍 Python Win")


