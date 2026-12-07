import random
top_of_range = int(input("Enter a number : "))
r = random.randrange(0,top_of_range)
#print(r)
guesses = 1
while True:
    guess = int(input("Guess a number : "))
    if guess > r:
        print("lower")
        guesses+=1
        continue
    elif guess < r:
        print("Higher")
        guesses+=1
        continue
    else:
        print("Congratulations ! You got it correct in",guesses,end=" guesses")
        break

