print("Welcome to the IPL Quiz")
playing = input("Do you want to start the quiz ? ")
if playing != "yes":
    quit()
print("Okay! Lets Play :) ")
print("Rule-answers in small letters only")
score = 0
ans1 = input("Who has scored the most hundreds in the IPL ? ").strip().lower()
if ans1 != "virat kohli":
    print("Its a Wrong answer :( ")
else:
    score = score+1
ans2 = input("Who won the 2016 IPL season ? ").strip().lower()
if ans2 != "sunrisers hyderabad":
    print("Its a wrong answer :( ")
else:
    score = score + 1
ans3 = input("Who is the captain of Delhi capitals in 2026 ?").strip().lower()
if ans3 != "axar patel":
    print("Its a wrong answer :( ")
else:
    score = score+1
ans4 = input("Who won the Orange Cap in IPL 2013 ? ").strip().lower()
if ans4 != "chris gayle":
    print("Its a wrong answer :( ")
else:
    score = score + 1
ans5 = input("Which IPL team has not won a trophy yet ? ").strip().lower()
if ans5 in ("pbks","dc"):
    score = score + 1
    print("Congratulations ! You got all correct")
else:
    print("Its a wrong answer :(")

print("Your score is",score)