import random

Dicerolling = True
while Dicerolling:
    print(random.randint(1,6))
    playagain = input("Do you want play again [yes/no]:")
    
    if playagain.strip().lower() == "yes":
        continue
    else:
        print("game is over")
        break
