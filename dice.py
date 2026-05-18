import random
while True : 
    roll_dice = input("Roll the dice (y/n):") 
    if roll_dice == "y":
        print ("The dice are rolled")
        dice1 = random.randint(1, 6)
        dice2 = random .randint(1, 6)
        print(f"You rolled: ({dice1}, {dice2})")
    elif roll_dice == "n" :
        print ("Thank you for playing")
        break
    else:
        print ("Invalid choice")