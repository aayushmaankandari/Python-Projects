name = input("Type your name : ")
print("Welcome ",name,"to this adventure ")
answer = input("You can go right or left . Type right to go right and left to left: ").lower()
if answer == "right":
    ans2 = input("Now you can choose swim or walk around the river. ")
    if ans2 == "walk":
        print("You walked for few miles and died and you lost. ")
    elif ans2 == "swim":
        print("You swam and eaten by an alligator. ")
    else:
        print("Type a valid choice:")
elif answer == "left":
    answer = input("You come to a bridge . Do you want to walk through it or use the bike to jump through it : ")
    if answer == "walk":
        answer = input("You met a stranger . Do you want to talk with him ? Type yes/no ")
        if answer == "yes":
            print("You lost he killed you .")
        else:
            answer = input("There is a car. Choose Car or Walk :").lower()
            if answer == "car":
                print("There was a time bomb in it . You lost ")
            elif answer == "walk":
                print("Congratulations You won ")
            else:
                print("Type a valid choice ")
    elif answer == "bike":
        print("You died because of faulty bike .")
    else:
        print("Type a valid choice :")
else:
    print("Type a valid choice: ")

