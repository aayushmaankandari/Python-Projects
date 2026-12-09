import random
def roll():
    roll = random.randint(1,6)
    return roll
while True:
    players = input("How many Players want to play this game ? (2-4): ")
    if players.isdigit():
        players = int(players)
        if 2<=players<=4:
            break
        else:
            print("Players must be 2-4 ")
    else:
            print("Invalid !,try again ")
max_score = 50
player_score = [0 for _ in range(players)]

while max(player_score)<max_score:
    for players_idx in range(players):
        print("Player ",players_idx+1," turn has started\n")
        print("Your total score is :",player_score[players_idx])
        currentscore = 0
        while True:
            should_roll = input("Do you want to roll ? (y/n) ")
            if should_roll.lower() != "y":
               break

            value = roll()
            if value == 1:
                print("You rolled a 1 ,Turn Done ")
                currentscore = 0
                break
            else:
                currentscore += value
                print("You rolled a ",value)

            print("Your score is ",currentscore)

        player_score[players_idx] += currentscore
        print("Your score is ",player_score[players_idx])

max_score = max(player_score)
winning_idx = player_score.index(max_score)
print("Player number ",winning_idx+1,"won with a score of ",max_score)